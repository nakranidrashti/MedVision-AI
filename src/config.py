
from pathlib import Path
import logging

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Main directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

IMAGE_DIR = RAW_DATA_DIR / "images"
REPORT_DIR = RAW_DATA_DIR / "reports"

OUTPUT_DIR = BASE_DIR / "outputs"
MANIFEST_DIR = OUTPUT_DIR / "manifests"
AUDIT_DIR = OUTPUT_DIR / "audit_reports"
VISUALIZATION_DIR = OUTPUT_DIR / "visualizations"

NOTEBOOK_DIR = BASE_DIR / "notebooks"
LOG_DIR = BASE_DIR / "logs"

# Dataset URLs
IMAGE_ARCHIVE_URL = (
    "https://openi.nlm.nih.gov/imgs/collections/NLMCXR_png.tgz"
)

REPORT_ARCHIVE_URL = (
    "https://openi.nlm.nih.gov/imgs/collections/NLMCXR_reports.tgz"
)

# Expected archive sizes in bytes
EXPECTED_IMAGE_ARCHIVE_SIZE = 1360814128
EXPECTED_REPORT_ARCHIVE_SIZE = 1112632

# Logging configuration
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "medvision.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("MedVisionAI")
