import logging
from pathlib import Path

def setup_logger():
    logger = logging.getLogger("cloud_cost_optimizer")
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return logger
    log_file = Path("application.log")

    file_handler = logging.FileHandler(log_file)

    console_handler = logging.StreamHandler()

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger