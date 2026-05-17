from loguru import logger
import os
from datetime import datetime

log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, f"auto_test_{datetime.now().strftime('%Y%m%d')}.log")

logger.add(
    sink=log_file,
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: module}:{function}:{line} - {message}",
    level="INFO",
    rotation="100 MB",
    retention="7 days"
)

__all__ = ["logger"]