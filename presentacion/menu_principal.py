from presentacion.albums_menu import mostrar_menu_albums
from presentacion.comments_menu import mostrar_menu_comments
from presentacion.photos_menu import mostrar_menu_photos
from presentacion.posts_menu import mostrar_menu_posts
from presentacion.todos_menu import mostrar_menu_todos
from presentacion.users_menu import mostrar_menu_users


def mostrar_menu_principal() -> None:
    while True:
        print("\n=========================================")
        print("   CLIENTE CRUD - API JSONPLACEHOLDER")
        print("=========================================")
        print("1. Gestionar Comments")
        print("2. Gestionar Albums")
        print("3. Gestionar Photos")
        print("4. Gestionar Todos")
        print("5. Gestionar Users")
        print("6. Gestionar Posts (Referencia)")
        print("0. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_menu_comments()
        elif opcion == "2":
            mostrar_menu_albums()
        elif opcion == "3":
            mostrar_menu_photos()
        elif opcion == "4":
            mostrar_menu_todos()
        elif opcion == "5":
            mostrar_menu_users()
        elif opcion == "6":
            mostrar_menu_posts()
        elif opcion == "0":
            print("\nSaliendo de la aplicación...")
            break
        else:
            print("Opción no válida. Seleccione una opción del menú.")