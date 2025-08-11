import sys
import time
from colorama import init, Fore, Style
from src.orchestrator import Orchestrator
from src.utils.config_loader import load_config
import os

# Inicializar colorama
init(autoreset=True)


# Crear banner
def print_banner():
    banner = "____ ___ ____  _____           _  ______  __  __  ____ \n/ ___|_ _|  _ \\| ____|         | |/ /  _ \\|  \\/  |/ ___|\n\\___ \\| || |_) |  _|    _____  | ' /| |_) | |\\/| | |  _ \n ___) | ||  _ <| |___  |_____| | . \\|  __/| |  | | |_| |\n|____/___|_| \\_\\_____|         |_|\\_\\_|   |_|  |_|\\____|\n                                                        "
    print(Fore.CYAN + banner)


def print_menu():
    print(Fore.YELLOW + "Comandos disponibles:")
    print(Fore.GREEN + " start       " + Style.RESET_ALL + "Iniciar flujo_trabajo para una base de datos")
    print(Fore.GREEN + " status      " + Style.RESET_ALL + "Mostrar estado de los workflows en ejecución")
    print(Fore.GREEN + " retry       " + Style.RESET_ALL + "Reintentar flujo_trabajo fallido")
    print(Fore.GREEN + " exit        " + Style.RESET_ALL + "Salir de la aplicación")


def cli_loop():
    orch = Orchestrator(max_workers=3)
    while True:
        print_banner()
        print_menu()
        cmd = input(Fore.BLUE + 'cmd> ' + Style.RESET_ALL).strip().split()
        if not cmd:
            continue
        action = cmd[0].lower()

        if action == 'start':
            db_name = input('Que quiere ejecutar? (ej: Loreal_Ventas): ').strip()
            # Validar configuración
            try:
                config = load_config(db_name)
            except Exception as e:
                print(Fore.RED + f"Error al cargar la configuracion para '{db_name}': {e}")
                continue
            Periodo = input('Período (AAAAMM): ').strip()
            orch.submit(db_name, Periodo)

        elif action == 'status':
            orch.status()

        elif action == 'retry':
            db_name = input('Nombre de la ejecucion a reintentar (ej: Loreal_Ventas): ').strip()
            Periodo = input('Período (AAAAMM): ').strip()
            orch.retry(db_name, Periodo)

        elif action == 'exit':
            print(Fore.MAGENTA + 'Saliendo...')
            orch.shutdown()  # Apagamos el executor solo cuando todos los trabajos hayan terminado
            sys.exit(0)

        else:
            print(Fore.RED + 'Comando no reconocido.')

        time.sleep(4)
        os.system('cls')
