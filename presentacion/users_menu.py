from negocio.users_servicio import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_user_por_id,
    obtener_users,
)
from presentacion.entradas import pausar, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_users() -> None:
    while True:
        print("\n=== MENÚ USERS ===")
        print("1. Consultar todos los users")
        print("2. Consultar user por ID")
        print("3. Crear user")
        print("4. Actualizar user")
        print("5. Eliminar user")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_users(), "Consultar todos los users")
            pausar()
        elif opcion == "2":
            user_id = solicitar_id("ID del user")
            if user_id is not None:
                mostrar_resultado(obtener_user_por_id(user_id), f"Consultar user #{user_id}")
            pausar()
        elif opcion == "3":
            name = solicitar_texto("nombre completo")
            if name is None:
                pausar()
                continue
            username = solicitar_texto("nombre de usuario (username)")
            if username is None:
                pausar()
                continue
            email = solicitar_texto("correo electrónico")
            if email is None:
                pausar()
                continue
            phone = solicitar_texto("teléfono")
            if phone is None:
                pausar()
                continue
            website = solicitar_texto("sitio web")
            if website is None:
                pausar()
                continue
            mostrar_resultado(crear_user(name, username, email, phone, website), "Crear user")
            pausar()
        elif opcion == "4":
            user_id = solicitar_id("ID del user a actualizar")
            if user_id is None:
                pausar()
                continue
            name = solicitar_texto("nuevo nombre completo")
            if name is None:
                pausar()
                continue
            username = solicitar_texto("nuevo username")
            if username is None:
                pausar()
                continue
            email = solicitar_texto("nuevo correo electrónico")
            if email is None:
                pausar()
                continue
            phone = solicitar_texto("nuevo teléfono")
            if phone is None:
                pausar()
                continue
            website = solicitar_texto("nuevo sitio web")
            if website is None:
                pausar()
                continue
            mostrar_resultado(
                actualizar_user(user_id, name, username, email, phone, website),
                f"Actualizar user #{user_id}",
            )
            pausar()
        elif opcion == "5":
            user_id = solicitar_id("ID del user a eliminar")
            if user_id is not None:
                mostrar_resultado(eliminar_user(user_id), f"Eliminar user #{user_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")