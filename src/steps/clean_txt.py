from pathlib import Path
from .step_base import Step
import chardet
import re
import duckdb


class CleanTxtStep(Step):
    def __init__(self):
        super().__init__("clean_txt")

    def execute(self, context: dict) -> None:
        config = context["config"]
        self.logger = context["logger"]
        notifier = context["notifier"]
        db_name = context["db_name"]
        step_index = context["step_index"]

        notifier.on_step(db_name, self.name, step_index)

        txt_folder = Path(config["txt_limpieza"])
        if not txt_folder.is_dir():
            raise FileNotFoundError(f"Carpeta de txt no encontrada: {txt_folder}")

        # Funciones de limpieza acumulativas
        cleaning_functions = [
            self.clean_line,
            # Puedes agregar más funciones aquí
        ]

        for file_path in txt_folder.glob("*.txt"):
            encoding = self.detect_encoding(file_path)
            with file_path.open("r", encoding=encoding) as f:
                lines = f.readlines()

            # Aplicar funciones de limpieza
            cleaned_lines = [self.apply_cleaning_pipeline(line.rstrip("\n"), cleaning_functions) for line in lines]

            # Añadir línea en blanco final solo si no existe
            if not cleaned_lines or cleaned_lines[-1].strip() != "":
                cleaned_lines.append("")

            with file_path.open("w", encoding="utf-8") as f:
                f.write("\n".join(cleaned_lines))

            self.logger.info(f"Archivo limpio: {file_path.name}")
            self.validate_txt_structure(file_path)

    def detect_encoding(self, file_path: Path) -> str:
        with file_path.open("rb") as f:
            rawdata = f.read(10000)  # Leer primeros 10 KB
        result = chardet.detect(rawdata)
        encoding = result.get("encoding")
        # Forzar utf-8 si no detecta o si detecta ascii
        if not encoding or encoding.lower() == 'ascii':
            return 'utf-8'
        return encoding

    def apply_cleaning_pipeline(self, line: str, funcs: list) -> str:
        for func in funcs:
            line = func(line)
        return line

    def clean_line(self, line: str) -> str:
        # Elimina '|' dentro de comillas
        matches = list(re.finditer(r'"(.*?)"', line))
        for match in matches:
            original = match.group(0)
            inner = match.group(1)
            if "|" in inner:
                cleaned = original.replace("|", "")
                line = line.replace(original, cleaned)
        return line

    def clean_line_v2(self, line: str) -> str:
        # Otra limpieza futura
        return line  # Sin cambios por ahora

    def validate_txt_structure(self, ruta: Path):
        try:
            # Intentar leer el archivo como tabla delimitada por '|'
            duckdb.query(f"""
                SELECT * 
                FROM read_csv_auto('{ruta}', delim='|', header=True)
                LIMIT 5
            """)
            self.logger.info(f"✔ Estructura válida en {ruta.name}")
        except Exception as e:
            self.logger.warning(f"❌ Error de estructura en {ruta.name}: {e}")
