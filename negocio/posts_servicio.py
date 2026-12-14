from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["posts"]


def obtener_posts():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_post_por_id(post_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{post_id}")


def crear_post(user_id: int, title: str, body: str):
    payload = {
        "userId": user_id,
        "title": title,
        "body": body,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_post(post_id: int, user_id: int, title: str, body: str):
    payload = {
        "id": post_id,
        "userId": user_id,
        "title": title,
        "body": body,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{post_id}", payload=payload)


def eliminar_post(post_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{post_id}")