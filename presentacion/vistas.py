from typing import Any


def mostrar_resultado(resultado: dict[str, Any], titulo_operacion: str) -> None:
    """Muestra el estado HTTP, mensaje y datos devueltos por una operación de negocio."""
    print(f"\n--- {titulo_operacion} ---")
    if resultado.get("status_code") is not None:
        print(f"Código HTTP: {resultado['status_code']}")
    print(f"Estado: {resultado.get('mensaje', 'Sin mensaje')}")

    datos = resultado.get("data")
    if not resultado.get("ok"):
        if isinstance(datos, dict) and datos:
            print(f"Detalle: {datos}")
        return

    if isinstance(datos, list):
        print(f"Total de registros obtenidos: {len(datos)}")
        if not datos:
            print("No hay registros para mostrar.")
            return
        limite = min(len(datos), 10)
        for item in datos[:limite]:
            print(f"  - {item}")
        if len(datos) > limite:
            print(f"  ... ({len(datos) - limite} registros adicionales omitidos para facilitar la lectura)")
    elif isinstance(datos, dict):
        if datos:
            for clave, valor in datos.items():
                print(f"  {clave}: {valor}")
        else:
            print("Respuesta vacía ({}).")
    elif datos is not None:
        print(f"Respuesta: {datos}")