from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["photos"]


def obtener_photos():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_photo_por_id(photo_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{photo_id}")


def crear_photo(album_id: int, title: str, url: str, thumbnail_url: str):
    payload = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str):
    payload = {
        "id": photo_id,
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{photo_id}", payload=payload)


def eliminar_photo(photo_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{photo_id}")