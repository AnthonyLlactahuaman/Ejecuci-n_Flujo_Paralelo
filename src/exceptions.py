class WorkflowException(Exception):
    """
    Excepción base para cualquier error dentro del flujo de trabajo.
    """
    pass


class ConfigError(WorkflowException):
    """
    Error al cargar o interpretar la configuración (YAML/JSON).
    """
    def __init__(self, message: str):
        super().__init__(f"ConfigError: {message}")


class StateError(WorkflowException):
    """
    Error al guardar o restaurar el estado (checkpoint).
    """
    def __init__(self, message: str):
        super().__init__(f"StateError: {message}")


class DBConnectionError(WorkflowException):
    """
    Error al conectar con la base de datos.
    """
    def __init__(self, db_name: str, orig_exc: Exception):
        super().__init__(f"DBConnectionError [{db_name}]: {orig_exc}")
        self.__cause__ = orig_exc


class TableCreationError(WorkflowException):
    """
    Error al crear la tabla en la base de datos.
    """
    def __init__(self, table_name: str, orig_exc: Exception):
        super().__init__(f"TableCreationError [{table_name}]: {orig_exc}")
        self.__cause__ = orig_exc


class DataLoadError(WorkflowException):
    """
    Error al cargar datos desde el TXT a la tabla.
    """
    def __init__(self, source: str, orig_exc: Exception = None):
        # Asegúrate de que el mensaje se construye correctamente
        if orig_exc:
            super().__init__(f"DataLoadError [{source}]: {orig_exc}")
        else:
            super().__init__(f"DataLoadError [{source}]: No se proporcionó una excepción original.")

        self.__cause__ = orig_exc  # Asignamos la causa para una mejor trazabilidad de errores


class ProcExecutionError(WorkflowException):
    """
    Error al ejecutar un procedimiento almacenado.
    """
    def __init__(self, proc_name: str, orig_exc: Exception):
        super().__init__(f"ProcExecutionError [{proc_name}]: {orig_exc}")
        self.__cause__ = orig_exc


class ExportError(WorkflowException):
    """
    Error al exportar los datos desde la base de datos.
    """
    def __init__(self, export_target: str, orig_exc: Exception):
        super().__init__(f"ExportError [{export_target}]: {orig_exc}")
        self.__cause__ = orig_exc
