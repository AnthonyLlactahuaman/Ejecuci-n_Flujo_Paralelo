import pyodbc
import logging


class MSSQLConnection:
    def __init__(self, config):
        self.config = config
        self.conn = None
        self.logger = logging.getLogger("mssql_connection")

    def connect(self):
        try:
            conn_str = (
                f"DRIVER={{{self.config['driver']}}};"
                f"SERVER={self.config['server']},1434;"
                f"DATABASE={self.config['database']};"
                f"UID={self.config['username']};"
                f"PWD={self.config['password']}"
            )
            self.conn = pyodbc.connect(conn_str)
            self.logger.info("Conexión a SQL Server establecida")
        except Exception as e:
            self.logger.error(f"Error de conexión: {e}")
            raise Exception("No se pudo establecer la conexión con la base de datos.")

    def exec_proc(self, proc_name: str, params: dict):
        if not self.conn:
            raise Exception("No hay conexión a la base de datos.")
        cursor = self.conn.cursor()
        param_str = ", ".join(f"@{k}=?" for k in params)
        sql = f"EXEC {proc_name} {param_str}"
        cursor.execute(sql, *params.values())
        self.conn.commit()
        self.logger.info(f"Procedimiento '{proc_name}' ejecutado correctamente.")
