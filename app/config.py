"""
VisionGuard AI Configuration

Centralized configuration for the entire application.
Avoid hardcoding values throughout the project.
"""

from pathlib import Path

# -------------------------------------------------------------------
# Project Directories
# -------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

APP_DIR = BASE_DIR / "app"
MODELS_DIR = APP_DIR / "models"
DATA_DIR = APP_DIR / "data"
LOGS_DIR = APP_DIR / "logs"
SNAPSHOTS_DIR = APP_DIR / "snapshots"

# -------------------------------------------------------------------
# Database
# -------------------------------------------------------------------

DATABASE_PATH = BASE_DIR / "visionguard.db"

# -------------------------------------------------------------------
# YOLO Model
# -------------------------------------------------------------------

MODEL_PATH = MODELS_DIR / "best.pt"

# -------------------------------------------------------------------
# Camera
# -------------------------------------------------------------------

CAMERA_ID = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
TARGET_FPS = 30

# -------------------------------------------------------------------
# Detection
# -------------------------------------------------------------------

CONFIDENCE_THRESHOLD = 0.50
IOU_THRESHOLD = 0.45

# -------------------------------------------------------------------
# Logging
# -------------------------------------------------------------------

LOG_FILE = LOGS_DIR / "visionguard.log"

# -------------------------------------------------------------------
# Application
# -------------------------------------------------------------------

APP_NAME = "VisionGuard AI"
APP_VERSION = "1.0.0"