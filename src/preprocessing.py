"""
Data Preprocessing Module
"""

import pandas as pd


def convert_date(df):
    """
    Convert Dt_Customer to datetime format.
    """

    df = df.copy()

    df["Dt_Customer"] = pd.to_datetime(
        df["Dt_Customer"],
        format="%Y-%m-%d"
    )

    return df


def remove_duplicates(df):
    """
    Remove duplicate rows.
    """
    return df.drop_duplicates()


def clean_income(df):
    """
    Clean Income column.
    """
    df = df.copy()

    median_income = df["Income"].median()

    df["Income"] = df["Income"].fillna(median_income)

    return df


def fix_datatypes(df):
    """
    Convert object columns to category.
    """
    df = df.copy()

    categorical_cols = [
        "Education",
        "Marital_Status",
        "Country"
    ]

    for col in categorical_cols:
        df[col] = df[col].astype("category")

    return df


def preprocess_data(df):
    """
    Complete preprocessing pipeline.
    """

    df = convert_date(df)

    df = remove_duplicates(df)

    df = clean_income(df)

    df = fix_datatypes(df)

    return df

def save_processed_data(df, output_path):
    """
    Save processed dataframe to CSV.
    """
    df.to_csv(output_path, index=False)