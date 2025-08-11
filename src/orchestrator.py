from concurrent.futures import ProcessPoolExecutor
from src.flujo_trabajo.concrete_workflow import ConcreteWorkflow
from src.utils.config_loader import load_config
from src.utils.state_manager import StateManager


def job_wrapper(db_name, Periodo, config):
    # llama al flujo de trabajo
    wf = ConcreteWorkflow(db_name, config, Periodo)
    wf.run()


class Orchestrator:
    """
    Maneja el despacho y seguimiento de múltiples workflows en paralelo.
    Hasta 3 procesos concurrentes.
    """
    def __init__(self, max_workers: int = 3):
        self.executor = ProcessPoolExecutor(max_workers=max_workers)
        self.jobs = {}  # db_name -> Future

    def submit(self, db_name: str, Periodo: str) -> None:
        """
        Envía un nuevo flujo_trabajo para ejecutarse en background.
        """
        config = load_config(db_name)
        # Envia el job_wrapper
        future = self.executor.submit(job_wrapper, db_name, Periodo, config)
        self.jobs[db_name] = future
        print(f"[{db_name}] enviado al executor.")

    def status(self) -> None:
        """
        Muestra el estado de cada flujo_trabajo: pending, running, completed o error.
        """
        for db_name, future in self.jobs.items():
            if future.running():
                state = "⏳ ejecutando"
            elif future.done():
                exc = future.exception()
                state = f"❌ error: {exc}" if exc else "✅ completado"
            else:
                state = "⏱ pending"
            print(f"{db_name}: {state}")

    def retry(self, db_name: str, Periodo: str) -> None:
        """
        Reintenta un flujo_trabajo que falló, eliminando el archivo de estado y reemitiendo la tarea.
        """
        # Eliminar el archivo de estado del flujo
        state_manager = StateManager(db_name)
        state_manager.clear()  # Elimina el archivo .json de checkpoint

        # Reenviar el flujo desde el primer paso
        print(f"Reiniciando el flujo para '{db_name}' desde el primer paso...")
        self.submit(db_name, Periodo)  # Reenviar el flujo como si fuera un 'start'

    def shutdown(self) -> None:
        """
        Cierra el executor de manera ordenada solo cuando todos los trabajos hayan terminado.
        """
        print("Esperando que todos los trabajos terminen antes de apagar el executor...")
        self.executor.shutdown(wait=True)
        print("Executor apagado.")
