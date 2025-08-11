from pathlib import Path
from .step_base import Step
import os


class LastCleanStep(Step):
    def __init__(self):
        super().__init__("last_clean")

    def execute(self, context: dict) -> None:
        config = context['config']
        logger = context['logger']
        notifier = context['notifier']
        db_name = context['db_name']
        step_index = context['step_index']

        notifier.on_step(db_name, self.name, step_index)
        txt_folder = Path(config['ruta_export'])

        if not txt_folder.is_dir():
            raise FileNotFoundError(f"Carpeta de txt no encontrada: {txt_folder}")

        # Archivos esperados
        files = {
            'Conciliacion': self.clean_conciliacion,
            'Duplicados_Cia': self.clean_dup_cia,
            'Duplicados_Sunat': self.clean_dup_sunat,
            # 'Diferencia_Montos': self.clean_dif_montos,
            # 'NO_MATCH': self.clean_no_match,
        }

        for file_name, func in files.items():
            path = None
            for archivo in os.listdir(txt_folder):
                if file_name.upper() in archivo.upper():
                    path = txt_folder / archivo
                    break
            if path is None or not path.exists():
                logger.warning(f"Archivo no encontrado: {file_name}")
                continue
            try:
                header = config.get(file_name, '')
                func(path, header)
                logger.info(f"{file_name} limpiado correctamente")
            except Exception as e:
                logger.error(f"Error limpiando {file_name}: {e}")

    def clean_conciliacion(self, path, header):
        self._clean_file(path, header)

    def clean_dup_cia(self, path, header):
        self._clean_file(path, header)

    def clean_dup_sunat(self, path, header):
        self._clean_file(path, header)

    def _clean_file(self, path, header):
        with open(path, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()

        lineas_corregidas = []
        for linea in lineas:
            linea = linea.replace('|.', '|0.')
            linea = linea.replace('|-.', '|-0.|')
            lineas_corregidas.append(linea)

        if header:
            lineas_corregidas.insert(0, header.strip() + '\n')

        with open(path, 'w', encoding='utf-8') as archivo:
            archivo.writelines(lineas_corregidas)
