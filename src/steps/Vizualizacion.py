from .step_base import Step
from pathlib import Path
import pandas as pd


class VizualizacionStep(Step):
    def __init__(self):
        super().__init__("vizualizacion")

    def execute(self, context: dict) -> None:
        config = context['config']
        logger = context['logger']
        notifier = context['notifier']
        db_name = context['db_name']
        step_index = context['step_index']

        notifier.on_step(db_name, self.name, step_index)

        txt_folder = Path(config['ruta_export'])
        if not txt_folder.exists() or not txt_folder.is_dir():
            raise FileNotFoundError(f"Carpeta no encontrada: {txt_folder}")

        expected_files = [
            'Conciliacion', 'Duplicados_Cia', 'Duplicados_Sunat',
            'MATCH', 'NO_MATCH'
        ]

        # Definir la ruta de salida para el archivo Excel
        excel_path = txt_folder / 'Concialicion_SIRE.xlsx'

        # Usar pandas ExcelWriter para escribir los archivos en diferentes hojas
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            for txt_pattern in expected_files:
                # Buscar archivos que contengan el patrón esperado en su nombre
                found_files = list(txt_folder.glob(f"*{txt_pattern}*.txt"))
                if found_files:
                    for file_path in found_files:
                        try:
                            # Leer el archivo como DataFrame de pandas
                            df = pd.read_csv(file_path, sep='|', dtype=str, encoding='utf-8', engine='c')
                            # Crear nombre para la hoja del Excel (max 31 caracteres)
                            sheet_name = file_path.stem[:31]
                            df.to_excel(writer, sheet_name=sheet_name, index=False)
                            logger.info(f"Archivo '{file_path.name}' exportado a hoja '{sheet_name}'")
                        except Exception as e:
                            logger.warning(f"No se pudo procesar '{file_path.name}': {e}")
                else:
                    logger.warning(f"No se encontró archivo con el patrón '{txt_pattern}' en {txt_folder}")

        logger.info(f"Archivo de visualización generado: {excel_path}")
