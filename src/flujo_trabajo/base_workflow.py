from src.utils.state_manager import StateManager
from src.utils.logger import get_logger
from src.utils.notifier import ConsoleNotifier
from src.exceptions import WorkflowException


class BaseWorkflow:
    """
    Define el esqueleto del flujo de trabajo:
      1) Restaurar checkpoint
      2) Iterar pasos desde checkpoint
      3) Guardar checkpoint después de cada paso
      4) Limpiar checkpoint al finalizar
    Subclases deben definir `steps` (lista de objetos Step) y
    pueden extender la inicialización.
    """
    def __init__(self, db_name: str, config: dict, Periodo: str):
        self.db_name = db_name
        self.config = config
        self.Periodo = Periodo
        self.state_manager = StateManager(db_name)
        self.logger = get_logger(db_name)
        self.notifier = ConsoleNotifier()

        # Lista de instancias Step, creada en la subclase
        self.steps = []  # debe completarse en concrete_workflow

    def run(self) -> None:
        """
        Ejecuta el flujo completo, reanudando desde checkpoint si existe.
        """
        try:
            self.notifier.on_start(self.db_name)
            start_idx = self.state_manager.load()
            for idx, step in enumerate(self.steps):
                if idx < start_idx:
                    continue  # ya ejecutado
                # Preparar contexto
                context = {
                    'db_name': self.db_name,
                    'config': self.config,
                    'Periodo': self.Periodo,
                    'state_manager': self.state_manager,
                    'logger': self.logger,
                    'notifier': self.notifier,
                    'db_strategy': getattr(self, 'db_strategy', None),
                    'step_index': idx
                }
                # Ejecutar el paso
                step.execute(context)
                # Guardar checkpoint al completar
                self.state_manager.save(idx + 1)
            # Si llega aquí, todo se completó
            self.notifier.on_success(self.db_name)
            self.state_manager.clear()
        except WorkflowException as we:
            # Notificar error específico de flujo_trabajo
            self.notifier.on_error(self.db_name, getattr(step, 'name', ''), we)
            raise
        except Exception as e:
            # Cualquier otro error
            self.notifier.on_error(self.db_name, getattr(step, 'name', ''), e)
            raise WorkflowException(str(e))