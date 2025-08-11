import logging


def get_logger(db_name: str) -> logging.Logger:
    """
    Configura y devuelve un logger con nombre de base de datos.
    Salida en consola con formato timestamp, nivel y mensaje.
    """
    logger = logging.getLogger(db_name)
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)

        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        ch.setFormatter(fmt)

        logger.addHandler(ch)
    return logger
