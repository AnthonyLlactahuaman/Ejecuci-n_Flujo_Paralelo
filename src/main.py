from src.cli import cli_loop


def main():
    """
    Punto de entrada principal. Arranca la interfaz de consola.
    """
    cli_loop()


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    main()
