from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["comments"]


def obtener_comments():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_comment_por_id(comment_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{comment_id}")


def crear_comment(post_id: int, name: str, email: str, body: str):
    payload = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_comment(comment_id: int, post_id: int, name: str, email: str, body: str):
    payload = {
        "id": comment_id,
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{comment_id}", payload=payload)


def eliminar_comment(comment_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{comment_id}")