"""
VisionGuard AI Logger

Provides a centralized logger for the application.
"""

from pathlib import Path
from loguru import logger

from app.config import LOG_FILE

# -------------------------------------------------------------------
# Create log directory if it doesn't exist
# -------------------------------------------------------------------

Path(LOG_FILE).parent.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------------------
# Configure Logger
# -------------------------------------------------------------------

logger.remove()

logger.add(
    LOG_FILE,
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    level="INFO",
    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level:<8} | "
        "{name}:{function}:{line} | "
        "{message}"
    ),
)

logger.add(
    sink=lambda msg: print(msg, end=""),
    level="INFO",
)

# -------------------------------------------------------------------
# Export Logger
# -------------------------------------------------------------------

app_logger = logger