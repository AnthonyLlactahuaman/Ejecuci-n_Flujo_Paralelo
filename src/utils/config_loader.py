import yaml
from pathlib import Path
import sys


def load_config(db_name: str) -> dict:
    """
    Carga y combina la configuración base (default.yaml)
    y la específica de la base de datos (db_name.yaml).
    """
    # base_path = Path(__file__).parent.parent.parent / "config"
    if getattr(sys, 'frozen', False):
        base_path = Path(sys.executable).parent / "config"
    else:
        # modo script normal
        base_path = Path(__file__).resolve().parents[2] / "config"

    # 1) Leer default.yaml
    default_file = base_path / "default.yaml"
    with open(default_file, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # 2) Leer db_name.yaml si existe
    specific_file = base_path / f"{db_name}.yaml"
    if specific_file.exists():
        with open(specific_file, 'r', encoding='utf-8') as f:
            specific = yaml.safe_load(f)
        # Sobrescribe o extiende
        config.update(specific)
    else:
        config['db_name'] = db_name  # fallback mínimo

    return config
