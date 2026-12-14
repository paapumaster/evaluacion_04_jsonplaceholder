from auxiliares.validaciones import (
    validar_booleano_texto,
    validar_id_positivo,
    validar_texto_no_vacio,
)


def solicitar_id(etiqueta: str = "ID") -> int | None:
    """Solicita y valida un ID entero positivo; retorna None si es inválido."""
    raw = input(f"Ingrese {etiqueta}: ")
    id_valido = validar_id_positivo(raw)
    if id_valido is None:
        print(f"Error: '{raw.strip()}' no es un {etiqueta} válido. Debe ser un número entero mayor a 0.")
        return None
    return id_valido


def solicitar_texto(etiqueta: str) -> str | None:
    """Solicita un texto no vacío; retorna None si queda en blanco."""
    raw = input(f"Ingrese {etiqueta}: ")
    texto_valido = validar_texto_no_vacio(raw)
    if texto_valido is None:
        print(f"Error: el campo '{etiqueta}' no puede estar vacío.")
        return None
    return texto_valido


def solicitar_booleano(etiqueta: str = "completado (s/n)") -> bool | None:
    """Solicita una respuesta booleana; retorna None si no es válida."""
    raw = input(f"Ingrese {etiqueta}: ")
    valor = validar_booleano_texto(raw)
    if valor is None:
        print("Error: ingrese 's'/'n', 'si'/'no', 'true'/'false' o '1'/'0'.")
        return None
    return valor


def pausar() -> None:
    """Pausa breve para que el usuario lea los resultados en consola."""
    input("\nPresione Enter para continuar...")