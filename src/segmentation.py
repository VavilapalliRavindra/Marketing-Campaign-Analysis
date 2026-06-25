"""
Customer Segmentation Module
"""

import pandas as pd


def create_age_band(df):
    """
    Create Age_Band column.
    """

    df = df.copy()

    bins = [0, 30, 45, 60, 100]

    labels = [
        "Young",
        "Adult",
        "Middle Age",
        "Senior",
    ]

    df["Age_Band"] = pd.cut(
        df["Age"],
        bins=bins,
        labels=labels,
    )

    return df


def create_income_band(df):
    """
    Create Income_Band column.
    """

    df = df.copy()
    
    bins = [0, 30000, 60000, 90000, float("inf")]

    labels = [
        "Low",
        "Medium",
        "High",
        "Very High",
    ]

    df["Income_Band"] = pd.cut(
        df["Income"],
        bins=bins,
        labels=labels,
    )

    return df


def create_high_income(df):
    """
    High Income Customer
    """

    df = df.copy()

    df["High_Income"] = (
        df["Income"] > 75000
    )

    return df


def create_family_customer(df):
    """
    Family Customer
    """

    df = df.copy()

    df["Family_Customer"] = (
        df["Children"] > 0
    )

    return df


def create_campaign_responder(df):
    """
    Campaign Responder
    """

    df = df.copy()

    df["Campaign_Responder"] = (
        df["Response"] == 1
    )

    return df


def segmentation(df):
    """
    Complete Segmentation Pipeline
    """

    df = create_age_band(df)

    df = create_income_band(df)

    df = create_high_income(df)

    df = create_family_customer(df)

    df = create_campaign_responder(df)

    return df