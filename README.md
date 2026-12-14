# Evaluación 04 - CRUD con Python y API REST JSONPlaceholder

Aplicación de consola en Python organizada en capas (`auxiliares/`, `negocio/`, `presentacion/` y `main.py`) que consume la API REST **JSONPlaceholder** (`https://jsonplaceholder.typicode.com`) implementando operaciones `GET` (general y por ID), `POST`, `PUT` y `DELETE` sobre `comments`, `albums`, `photos`, `todos` y `users`, tomando `posts` como referencia.

## Estructura del proyecto
- `auxiliares/`: URLs base, endpoints, constantes y validaciones de entrada.
- `negocio/`: cliente HTTP y módulos de negocio por recurso.
- `presentacion/`: menús, captura de entradas y visualización de respuestas.
- `main.py`: punto de entrada de la aplicación.

## Instalación y ejecución
1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt