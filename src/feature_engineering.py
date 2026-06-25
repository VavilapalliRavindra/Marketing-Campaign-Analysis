"""
Feature Engineering Module
"""

import pandas as pd

REFERENCE_DATE = pd.Timestamp("2015-01-01")


def create_age(df):
    """
    Create Age column.
    """
    df = df.copy()

    df["Age"] = 2015 - df["Year_Birth"]

    return df


def create_children(df):
    """
    Create Children column.
    """
    df = df.copy()

    df["Children"] = df["Kidhome"] + df["Teenhome"]

    return df


def create_total_spend(df):
    """
    Create Total_Spend column.
    """
    df = df.copy()

    spend_cols = [
        "MntWines",
        "MntFruits",
        "MntMeatProducts",
        "MntFishProducts",
        "MntSweetProducts",
        "MntGoldProds",
    ]

    df["Total_Spend"] = df[spend_cols].sum(axis=1)

    return df


def create_total_purchases(df):
    """
    Create Total_Purchases column.
    """
    df = df.copy()

    purchase_cols = [
        "NumWebPurchases",
        "NumCatalogPurchases",
        "NumStorePurchases",
    ]

    df["Total_Purchases"] = df[purchase_cols].sum(axis=1)

    return df


def create_customer_tenure(df):
    """
    Create Customer_Tenure in days.
    """
    df = df.copy()

    df["Customer_Tenure"] = (
        REFERENCE_DATE - df["Dt_Customer"]
    ).dt.days

    return df


def feature_engineering(df):
    """
    Complete Feature Engineering Pipeline.
    """

    df = create_age(df)
    df = create_children(df)
    df = create_total_spend(df)
    df = create_total_purchases(df)
    df = create_customer_tenure(df)

    return df