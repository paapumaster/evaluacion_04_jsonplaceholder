from negocio.posts_servicio import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_post_por_id,
    obtener_posts,
)
from presentacion.entradas import pausar, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_posts() -> None:
    while True:
        print("\n=== MENÚ POSTS (REFERENCIA) ===")
        print("1. Consultar todos los posts")
        print("2. Consultar post por ID")
        print("3. Crear post")
        print("4. Actualizar post")
        print("5. Eliminar post")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_posts(), "Consultar todos los posts")
            pausar()
        elif opcion == "2":
            post_id = solicitar_id("ID del post")
            if post_id is not None:
                mostrar_resultado(obtener_post_por_id(post_id), f"Consultar post #{post_id}")
            pausar()
        elif opcion == "3":
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("título")
            if title is None:
                pausar()
                continue
            body = solicitar_texto("contenido")
            if body is None:
                pausar()
                continue
            mostrar_resultado(crear_post(user_id, title, body), "Crear post")
            pausar()
        elif opcion == "4":
            post_id = solicitar_id("ID del post a actualizar")
            if post_id is None:
                pausar()
                continue
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("nuevo título")
            if title is None:
                pausar()
                continue
            body = solicitar_texto("nuevo contenido")
            if body is None:
                pausar()
                continue
            mostrar_resultado(actualizar_post(post_id, user_id, title, body), f"Actualizar post #{post_id}")
            pausar()
        elif opcion == "5":
            post_id = solicitar_id("ID del post a eliminar")
            if post_id is not None:
                mostrar_resultado(eliminar_post(post_id), f"Eliminar post #{post_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")