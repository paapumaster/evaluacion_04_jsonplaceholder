from negocio.photos_servicio import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
)
from presentacion.entradas import pausar, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_photos() -> None:
    while True:
        print("\n=== MENÚ PHOTOS ===")
        print("1. Consultar todos los photos")
        print("2. Consultar photo por ID")
        print("3. Crear photo")
        print("4. Actualizar photo")
        print("5. Eliminar photo")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_photos(), "Consultar todos los photos")
            pausar()
        elif opcion == "2":
            photo_id = solicitar_id("ID de la photo")
            if photo_id is not None:
                mostrar_resultado(obtener_photo_por_id(photo_id), f"Consultar photo #{photo_id}")
            pausar()
        elif opcion == "3":
            album_id = solicitar_id("ID del álbum (albumId)")
            if album_id is None:
                pausar()
                continue
            title = solicitar_texto("título")
            if title is None:
                pausar()
                continue
            url = solicitar_texto("URL de la imagen")
            if url is None:
                pausar()
                continue
            thumbnail_url = solicitar_texto("URL de miniatura (thumbnailUrl)")
            if thumbnail_url is None:
                pausar()
                continue
            mostrar_resultado(crear_photo(album_id, title, url, thumbnail_url), "Crear photo")
            pausar()
        elif opcion == "4":
            photo_id = solicitar_id("ID de la photo a actualizar")
            if photo_id is None:
                pausar()
                continue
            album_id = solicitar_id("ID del álbum (albumId)")
            if album_id is None:
                pausar()
                continue
            title = solicitar_texto("nuevo título")
            if title is None:
                pausar()
                continue
            url = solicitar_texto("nueva URL de la imagen")
            if url is None:
                pausar()
                continue
            thumbnail_url = solicitar_texto("nueva URL de miniatura (thumbnailUrl)")
            if thumbnail_url is None:
                pausar()
                continue
            mostrar_resultado(
                actualizar_photo(photo_id, album_id, title, url, thumbnail_url),
                f"Actualizar photo #{photo_id}",
            )
            pausar()
        elif opcion == "5":
            photo_id = solicitar_id("ID de la photo a eliminar")
            if photo_id is not None:
                mostrar_resultado(eliminar_photo(photo_id), f"Eliminar photo #{photo_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")