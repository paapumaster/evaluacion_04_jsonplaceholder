from negocio.comments_servicio import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comment_por_id,
    obtener_comments,
)
from presentacion.entradas import pausar, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_comments() -> None:
    while True:
        print("\n=== MENÚ COMMENTS ===")
        print("1. Consultar todos los comments")
        print("2. Consultar comment por ID")
        print("3. Crear comment")
        print("4. Actualizar comment")
        print("5. Eliminar comment")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_comments(), "Consultar todos los comments")
            pausar()
        elif opcion == "2":
            comment_id = solicitar_id("ID del comment")
            if comment_id is not None:
                mostrar_resultado(obtener_comment_por_id(comment_id), f"Consultar comment #{comment_id}")
            pausar()
        elif opcion == "3":
            post_id = solicitar_id("ID del post (postId)")
            if post_id is None:
                pausar()
                continue
            name = solicitar_texto("nombre")
            if name is None:
                pausar()
                continue
            email = solicitar_texto("correo electrónico")
            if email is None:
                pausar()
                continue
            body = solicitar_texto("cuerpo del comentario")
            if body is None:
                pausar()
                continue
            mostrar_resultado(crear_comment(post_id, name, email, body), "Crear comment")
            pausar()
        elif opcion == "4":
            comment_id = solicitar_id("ID del comment a actualizar")
            if comment_id is None:
                pausar()
                continue
            post_id = solicitar_id("ID del post (postId)")
            if post_id is None:
                pausar()
                continue
            name = solicitar_texto("nuevo nombre")
            if name is None:
                pausar()
                continue
            email = solicitar_texto("nuevo correo electrónico")
            if email is None:
                pausar()
                continue
            body = solicitar_texto("nuevo cuerpo del comentario")
            if body is None:
                pausar()
                continue
            mostrar_resultado(
                actualizar_comment(comment_id, post_id, name, email, body),
                f"Actualizar comment #{comment_id}",
            )
            pausar()
        elif opcion == "5":
            comment_id = solicitar_id("ID del comment a eliminar")
            if comment_id is not None:
                mostrar_resultado(eliminar_comment(comment_id), f"Eliminar comment #{comment_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")