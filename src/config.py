"""
Project Configuration
"""

from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Data Paths
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Images
IMAGES_DIR = BASE_DIR / "images"

# Dataset Paths
MARKETING_DATA = RAW_DATA_DIR / "marketing_campaign_data.csv"
DATA_DICTIONARY = RAW_DATA_DIR / "marketing_data_dictionary.csv"