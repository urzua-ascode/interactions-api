# Interactions API (Decoupled Implementation)

[cite_start]Este proyecto es una implementación funcional mínima de la API de Historial de Interacciones de Clientes, basada en los requerimientos del desafío técnico[cite: 28, 115].

[cite_start]La solución utiliza una arquitectura desacoplada donde el proceso de ingesta de datos (Batch Flow) está separado del servidor de la API, utilizando Docker Volumes para la persistencia de datos.

## Tecnologías Utilizadas

* **Python 3.9**
* **FastAPI** (Framework de API)
* **SQLite** (Base de datos relacional simple)
* **Docker** (Contenerización)

## Prerrequisitos

* Tener **Docker Desktop** instalado y corriendo en tu máquina.

## Estructura del Proyecto

```text
/interactions-api
├── Dockerfile             # Definición de la imagen Docker
├── main.py                # Código del servidor API (FastAPI)
├── init_db.py             # Script de ingesta de datos (ETL)
├── requirements.txt       # Dependencias de Python
├── README.md              # Instrucciones
└── data/                  # Carpeta local para datos (Volumen)
    ├── dummy_data.json    # Fuente de datos de entrada
    └── interactions.db    # Base de datos generada (Salida)