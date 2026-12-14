from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["todos"]


def obtener_todos():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_todo_por_id(todo_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{todo_id}")


def crear_todo(user_id: int, title: str, completed: bool):
    payload = {
        "userId": user_id,
        "title": title,
        "completed": completed,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_todo(todo_id: int, user_id: int, title: str, completed: bool):
    payload = {
        "id": todo_id,
        "userId": user_id,
        "title": title,
        "completed": completed,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{todo_id}", payload=payload)


def eliminar_todo(todo_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{todo_id}")