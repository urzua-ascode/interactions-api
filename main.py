from fastapi import FastAPI, HTTPException, Query
import sqlite3
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI()

# Definimos el modelo de datos para la respuesta (JSON)
class Interaction(BaseModel):
    interaction_id: str
    timestamp: str
    reason: str
    solution: str
    summary: str
    channel: str

class InteractionResponse(BaseModel):
    account_number: str
    items: List[Interaction]
    page: int
    limit: int
    total_items: int

def get_db_connection():
    # La API busca la DB en la misma carpeta montada
    db_path = "/app/data/interactions.db" 
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# Endpoint requerido: GET /interactions/{account_number}
@app.get("/interactions/{account_number}", response_model=InteractionResponse)
def get_interactions(
    account_number: str,
    page: int = Query(1, ge=1, description="Número de página"),
    limit: int = Query(2, ge=1, le=100, description="Items por página")
):
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Calcular offset para paginación
    offset = (page - 1) * limit

    # 2. Consultar datos filtrando por account_number
    query = '''
        SELECT interaction_id, timestamp, reason, solution, summary, channel 
        FROM interactions 
        WHERE account_number = ? 
        ORDER BY timestamp DESC
        LIMIT ? OFFSET ?
    '''
    cursor.execute(query, (account_number, limit, offset))
    rows = cursor.fetchall()

    # 3. Contar total para metadata (opcional pero útil para paginación)
    cursor.execute('SELECT COUNT(*) FROM interactions WHERE account_number = ?', (account_number,))
    total_items = cursor.fetchone()[0]
    
    conn.close()

    # 4. Formatear respuesta JSON
    items = [dict(row) for row in rows]
    
    return {
        "account_number": account_number,
        "items": items,
        "page": page,
        "limit": limit,
        "total_items": total_items
    }