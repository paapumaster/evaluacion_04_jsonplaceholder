from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["albums"]


def obtener_albums():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_album_por_id(album_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{album_id}")


def crear_album(user_id: int, title: str):
    payload = {
        "userId": user_id,
        "title": title,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_album(album_id: int, user_id: int, title: str):
    payload = {
        "id": album_id,
        "userId": user_id,
        "title": title,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{album_id}", payload=payload)


def eliminar_album(album_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{album_id}")