from abc import ABC, abstractmethod


class Step(ABC):
    """
    Clase base para cada paso del flujo_trabajo.
    Cada subclase debe implementar el método `execute(context)`.
    """
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def execute(self, context: dict) -> None:
        """
        Ejecuta el paso usando el contexto proporcionado.
        `context` contiene al menos:
          - config: dict de configuración
          - logger: Logger
          - notifier: ConsoleNotifier
          - state_manager: StateManager
          - db_strategy: DBStrategy (si aplica)
          - step_index: índice entero del paso actual
          - db_name: nombre de la BD
        """
        pass
