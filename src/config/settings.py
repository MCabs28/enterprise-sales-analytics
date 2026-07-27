from pathlib import Path

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Project Paths

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Source File

RAW_DATA_FILE = os.getenv("RAW_DATA_FILE", "Superstore.xls")

RAW_DATA_PATH = RAW_DATA_DIR / RAW_DATA_FILE

# Logging

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Database

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

# SQLAlchemy Connection URL

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DB_CONFIG['user']}:{DB_CONFIG['password']}"
    f"@{DB_CONFIG['host']}:"
    f"{DB_CONFIG['port']}/"
    f"{DB_CONFIG['database']}"
)
