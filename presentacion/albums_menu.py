from negocio.albums_servicio import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)
from presentacion.entradas import pausar, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_albums() -> None:
    while True:
        print("\n=== MENÚ ALBUMS ===")
        print("1. Consultar todos los albums")
        print("2. Consultar album por ID")
        print("3. Crear album")
        print("4. Actualizar album")
        print("5. Eliminar album")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_albums(), "Consultar todos los albums")
            pausar()
        elif opcion == "2":
            album_id = solicitar_id("ID del album")
            if album_id is not None:
                mostrar_resultado(obtener_album_por_id(album_id), f"Consultar album #{album_id}")
            pausar()
        elif opcion == "3":
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("título del álbum")
            if title is None:
                pausar()
                continue
            mostrar_resultado(crear_album(user_id, title), "Crear album")
            pausar()
        elif opcion == "4":
            album_id = solicitar_id("ID del album a actualizar")
            if album_id is None:
                pausar()
                continue
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("nuevo título del álbum")
            if title is None:
                pausar()
                continue
            mostrar_resultado(actualizar_album(album_id, user_id, title), f"Actualizar album #{album_id}")
            pausar()
        elif opcion == "5":
            album_id = solicitar_id("ID del album a eliminar")
            if album_id is not None:
                mostrar_resultado(eliminar_album(album_id), f"Eliminar album #{album_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")