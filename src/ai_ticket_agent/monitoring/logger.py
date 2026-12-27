import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from ai_ticket_agent.core.config import get_settings


def setup_logging(level: int = logging.INFO, log_dir: str = "logs") -> logging.Logger:
    logger = logging.getLogger("ai_ticket_agent")
    logger.setLevel(level)
    logger.propagate = False

    if not logger.handlers:
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        log_path = Path(log_dir)
        log_path.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(
            log_path / "triage.log",
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


logger = setup_logging(level=logging.getLevelNamesMapping()[get_settings().log_level])
