"""
Data Understanding Module
"""

import pandas as pd


def dataset_shape(df):
    """
    Returns the shape of the dataset.
    """
    return {
        "Rows": df.shape[0],
        "Columns": df.shape[1]
    }


def dataset_info(df):
    """
    Returns column information.
    """
    return pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum(),
        "Unique Values": df.nunique()
    })


def summary_statistics(df):
    """
    Returns summary statistics.
    """
    return df.describe(include="all")


def missing_values(df):
    """
    Returns missing value count and percentage.
    """
    missing = pd.DataFrame({
        "Missing Count": df.isnull().sum(),
        "Missing Percentage": round(df.isnull().mean()*100, 2)
    })

    return missing.sort_values(
        by="Missing Percentage",
        ascending=False
    )


def duplicate_records(df):
    """
    Returns duplicate record count.
    """
    return df.duplicated().sum()