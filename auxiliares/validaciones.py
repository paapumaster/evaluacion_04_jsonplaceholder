def validar_id_positivo(valor_texto: str) -> int | None:
    """Valida que un ID ingresado como texto sea un entero positivo mayor a 0."""
    if valor_texto is None:
        return None
    limpio = valor_texto.strip()
    if not limpio or not limpio.isdigit():
        return None
    numero = int(limpio)
    if numero <= 0:
        return None
    return numero


def validar_texto_no_vacio(valor_texto: str) -> str | None:
    """Valida que un campo de texto obligatorio no esté vacío."""
    if valor_texto is None:
        return None
    limpio = valor_texto.strip()
    return limpio if limpio else None


def validar_booleano_texto(valor_texto: str) -> bool | None:
    """Convierte respuestas tipo s/n, si/no, true/false, 1/0 a booleano."""
    if valor_texto is None:
        return None
    limpio = valor_texto.strip().lower()
    if limpio in ("s", "si", "sí", "true", "1", "completado", "completada"):
        return True
    if limpio in ("n", "no", "false", "0", "pendiente"):
        return False
    return None