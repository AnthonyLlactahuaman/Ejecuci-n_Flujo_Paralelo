from .step_base import Step
from src.exceptions import ProcExecutionError
from src.db.mssql_operations import MSSQLConnection


class ExecProcsStep(Step):
    def __init__(self):
        super().__init__("exec_procs")

    def execute(self, context: dict) -> None:
        config = context['config']
        notifier = context['notifier']
        logger = context['logger']
        db_name = context['db_name']
        step_index = context['step_index']
        Periodo = context['Periodo']

        notifier.on_step(db_name, self.name, step_index)

        # Crear y conectar a la base de datos en este paso
        db_connection = MSSQLConnection(config)
        db_connection.connect()

        if db_connection.conn is None:
            raise ProcExecutionError("No se pudo establecer la conexión con la base de datos.", None)
        else:
            logger.info("Conexión con la base de datos establecida correctamente!")

        # Variables disponibles para sustituir en los parámetros
        context_vars = {
            'Periodo': Periodo,
            'Tolerance': config.get('Tolerance'),
            'txt_carga_SUNAT': config.get('txt_carga_SUNAT'),
            'txt_carga_CIA': config.get('txt_carga_CIA'),
            'ruta_export': config.get('ruta_export'),
        }

        # Lista de procedimientos a ejecutar
        procs = config.get('procedures', [])

        def render_value(value):
            if isinstance(value, str):
                for key, val in context_vars.items():
                    placeholder = f"{{{{{key}}}}}"
                    value = value.replace(placeholder, str(val))
            return value

        for proc in procs:
            proc_name = proc.get('name')
            raw_params = proc.get('params', {})

            # Aplicar sustitución a todos los parámetros
            params = {k: render_value(v) for k, v in raw_params.items()}

            try:
                logger.info(f"Ejecutando stored procedure: {proc_name} con params {params}")
                db_connection.exec_proc(proc_name, params)
                logger.info(f"'{proc_name}' ejecutado correctamente")
            except Exception as e:
                logger.error(f"Error al ejecutar el procedimiento {proc_name}: {e}")
                raise ProcExecutionError(proc_name, e)