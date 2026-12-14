from negocio.todos_servicio import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
)
from presentacion.entradas import pausar, solicitar_booleano, solicitar_id, solicitar_texto
from presentacion.vistas import mostrar_resultado


def mostrar_menu_todos() -> None:
    while True:
        print("\n=== MENÚ TODOS ===")
        print("1. Consultar todos los todos")
        print("2. Consultar todo por ID")
        print("3. Crear todo")
        print("4. Actualizar todo")
        print("5. Eliminar todo")
        print("6. Regresar al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_resultado(obtener_todos(), "Consultar todos los todos")
            pausar()
        elif opcion == "2":
            todo_id = solicitar_id("ID del todo")
            if todo_id is not None:
                mostrar_resultado(obtener_todo_por_id(todo_id), f"Consultar todo #{todo_id}")
            pausar()
        elif opcion == "3":
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("título de la tarea")
            if title is None:
                pausar()
                continue
            completed = solicitar_booleano("¿está completada? (s/n)")
            if completed is None:
                pausar()
                continue
            mostrar_resultado(crear_todo(user_id, title, completed), "Crear todo")
            pausar()
        elif opcion == "4":
            todo_id = solicitar_id("ID del todo a actualizar")
            if todo_id is None:
                pausar()
                continue
            user_id = solicitar_id("ID de usuario (userId)")
            if user_id is None:
                pausar()
                continue
            title = solicitar_texto("nuevo título de la tarea")
            if title is None:
                pausar()
                continue
            completed = solicitar_booleano("¿está completada? (s/n)")
            if completed is None:
                pausar()
                continue
            mostrar_resultado(actualizar_todo(todo_id, user_id, title, completed), f"Actualizar todo #{todo_id}")
            pausar()
        elif opcion == "5":
            todo_id = solicitar_id("ID del todo a eliminar")
            if todo_id is not None:
                mostrar_resultado(eliminar_todo(todo_id), f"Eliminar todo #{todo_id}")
            pausar()
        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intente nuevamente.")