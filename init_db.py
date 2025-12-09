import sqlite3
import json
import os

# Rutas de archivos: Asumimos que dentro del contenedor los datos estarán en /app/data
DATA_DIR = "/app/data"
DB_PATH = os.path.join(DATA_DIR, 'interactions.db')
JSON_PATH = os.path.join(DATA_DIR, 'dummy_data.json')

def init_db():
    # Verificar que exista el archivo JSON de entrada
    if not os.path.exists(JSON_PATH):
        print(f"Error: No se encontró el archivo de entrada: {JSON_PATH}")
        return

    print(f"Conectando a la base de datos en: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Crear tabla (si no existe)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            interaction_id TEXT PRIMARY KEY,
            account_number TEXT,
            timestamp TEXT,
            channel TEXT,
            reason TEXT,
            solution TEXT,
            summary TEXT,
            agent_id TEXT
        )
    ''')

    # Leer los datos del archivo JSON externo
    print(f"Leyendo datos desde: {JSON_PATH}")
    with open(JSON_PATH, 'r') as f:
        data_list = json.load(f)

    # Preparar los datos para la inserción
    rows_to_insert = []
    for item in data_list:
        rows_to_insert.append((
            item['interaction_id'],
            item['account_number'],
            item['timestamp'],
            item['channel'],
            item['reason'],
            item['solution'],
            item['summary'],
            item['agent_id']
        ))

    # Insertar datos
    cursor.executemany('INSERT OR IGNORE INTO interactions VALUES (?,?,?,?,?,?,?,?)', rows_to_insert)
    conn.commit()
    conn.close()
    print(f"Ingesta completada. {len(rows_to_insert)} registros procesados en {DB_PATH}.")

if __name__ == '__main__':
    # Asegurar que el directorio existe dentro del contenedor
    os.makedirs(DATA_DIR, exist_ok=True)
    init_db()