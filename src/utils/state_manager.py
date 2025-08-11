import json
from pathlib import Path
import sys


class StateManager:
    """
    Memento para checkpoints: guarda el idx del paso actual
    y permite recargarlo para reanudar el flujo.
    """
    def __init__(self, db_name: str):
        if getattr(sys, 'frozen', False):
            json_path = Path(sys.executable).parent / "logs" / f"checkpoint_{db_name}.json"
        else:
            # modo script normal
            json_path = Path(__file__).resolve().parents[2] / "logs" / f"checkpoint_{db_name}.json"
        self.file = json_path

    def save(self, current_step: int, extras: dict = None) -> None:
        """
        Guarda el estado actual en disco.
        """
        state = {
            'current_step': current_step,
            'extras': extras or {}
        }
        with open(self.file, 'w', encoding='utf-8') as f:
            json.dump(state, f, indent=2)

    def load(self) -> int:
        """
        Carga el último checkpoint. Si no existe, retorna 0.
        """
        if not self.file.exists():
            return 0   # No hay checkpoint, iniciar desde paso 0
        with open(self.file, 'r', encoding='utf-8') as f:
            state = json.load(f)
        return state.get('current_step', 0)

    def clear(self) -> None:
        """
        Elimina el checkpoint cuando el flujo finaliza correctamente,
        para que la siguiente ejecución comience desde el paso 0.
        """
        if self.file.exists():
            self.file.unlink()
