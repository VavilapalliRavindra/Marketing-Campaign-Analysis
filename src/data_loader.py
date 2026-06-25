"""
Data Loading Module
"""

import pandas as pd
from src.config import MARKETING_DATA, DATA_DICTIONARY


def load_marketing_data():
    """
    Load the marketing campaign dataset.
    """
    return pd.read_csv(MARKETING_DATA)


def load_data_dictionary():
    """
    Load the data dictionary.
    """
    return pd.read_csv(DATA_DICTIONARY)