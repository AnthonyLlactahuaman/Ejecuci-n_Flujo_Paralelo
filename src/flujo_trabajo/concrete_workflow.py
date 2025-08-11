from src.flujo_trabajo.base_workflow import BaseWorkflow
from src.steps.clean_txt import CleanTxtStep
from src.steps.exec_procs import ExecProcsStep
from src.steps.LastClean import LastCleanStep
from src.steps.Vizualizacion import VizualizacionStep


class ConcreteWorkflow(BaseWorkflow):
    """
    Implementa el flujo_trabajo concreto, creando la lista de pasos
    según la configuración proporcionada.
    """
    STEP_MAPPING = {
        'clean_txt': CleanTxtStep,
        'exec_procs': ExecProcsStep,
        'LastClean': LastCleanStep,
        'Vizualizacion': VizualizacionStep,
    }

    def __init__(self, db_name: str, config: dict, Periodo: str):
        super().__init__(db_name, config, Periodo)
        self.steps = []
        for step_key in config.get('steps', []):
            step_cls = self.STEP_MAPPING.get(step_key)
            if not step_cls:
                raise ValueError(f"Paso desconocido en config: {step_key}")
            self.steps.append(step_cls())
