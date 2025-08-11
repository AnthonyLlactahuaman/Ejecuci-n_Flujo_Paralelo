class ConsoleNotifier:
    """
    Observer que emite en consola los eventos del flujo_trabajo:
    - Inicio
    - Cada paso
    - Éxito final
    - Error en paso
    """

    @staticmethod
    def on_start(db_name: str):
        print(f"[{db_name}] ➤ Inicio del flujo")

    @staticmethod
    def on_step(db_name: str, step_name: str, step_index: int):
        print(f"[{db_name}] ⏳ Paso {step_index+1}: {step_name} en ejecución...")

    @staticmethod
    def on_success(db_name: str):
        print(f"[{db_name}] ✅ Flujo completado exitosamente")

    @staticmethod
    def on_error(db_name: str, step_name: str, error: Exception):
        print(f"[{db_name}] ❌ Error en '{step_name}': {error}")
