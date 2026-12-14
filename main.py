from presentacion.menu_principal import mostrar_menu_principal


def main() -> None:
    try:
        mostrar_menu_principal()
    except KeyboardInterrupt:
        print("\n\nEjecución interrumpida por el usuario.")


if __name__ == "__main__":
    main()