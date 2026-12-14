from typing import Any
import requests
from auxiliares.constantes import TIMEOUT_SEGUNDOS


def realizar_peticion(
    metodo: str,
    url: str,
    payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Ejecuta una petición HTTP (GET, POST, PUT, DELETE) y devuelve un diccionario
    estandarizado con éxito, código de estado, datos y mensaje claro.
    """
    metodo_upper = metodo.upper()

    try:
        respuesta = requests.request(
            method=metodo_upper,
            url=url,
            json=payload,
            timeout=TIMEOUT_SEGUNDOS,
        )
    except requests.exceptions.Timeout:
        return {
            "ok": False,
            "status_code": None,
            "data": None,
            "mensaje": "Error de conexión: se agotó el tiempo de espera con la API.",
        }
    except requests.exceptions.ConnectionError:
        return {
            "ok": False,
            "status_code": None,
            "data": None,
            "mensaje": "Error de conexión: no fue posible conectarse a JSONPlaceholder.",
        }
    except requests.exceptions.RequestException as exc:
        return {
            "ok": False,
            "status_code": None,
            "data": None,
            "mensaje": f"Error inesperado en la solicitud HTTP: {exc}",
        }

    codigo = respuesta.status_code
    es_2xx = 200 <= codigo <= 299

    datos = None
    if respuesta.text and respuesta.text.strip():
        try:
            datos = respuesta.json()
        except ValueError:
            datos = respuesta.text

    if es_2xx:
        return {
            "ok": True,
            "status_code": codigo,
            "data": datos,
            "mensaje": f"Operación {metodo_upper} exitosa (HTTP {codigo}).",
        }

    mensaje_error = f"Error HTTP {codigo} al ejecutar {metodo_upper}."
    if codigo == 404:
        mensaje_error = f"Recurso no encontrado (HTTP 404) al ejecutar {metodo_upper}."
    elif 400 <= codigo < 500:
        mensaje_error = f"Solicitud inválida del cliente (HTTP {codigo})."
    elif codigo >= 500:
        mensaje_error = f"Error interno del servidor de la API (HTTP {codigo})."

    return {
        "ok": False,
        "status_code": codigo,
        "data": datos,
        "mensaje": mensaje_error,
    }