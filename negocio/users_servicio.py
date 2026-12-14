from auxiliares.constantes import ENDPOINTS
from negocio.cliente_http import realizar_peticion

RECURSO_URL = ENDPOINTS["users"]


def obtener_users():
    return realizar_peticion("GET", RECURSO_URL)


def obtener_user_por_id(user_id: int):
    return realizar_peticion("GET", f"{RECURSO_URL}/{user_id}")


def crear_user(name: str, username: str, email: str, phone: str, website: str):
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
    }
    return realizar_peticion("POST", RECURSO_URL, payload=payload)


def actualizar_user(user_id: int, name: str, username: str, email: str, phone: str, website: str):
    payload = {
        "id": user_id,
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
    }
    return realizar_peticion("PUT", f"{RECURSO_URL}/{user_id}", payload=payload)


def eliminar_user(user_id: int):
    return realizar_peticion("DELETE", f"{RECURSO_URL}/{user_id}")