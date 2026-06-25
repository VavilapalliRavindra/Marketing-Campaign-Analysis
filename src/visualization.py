"""
Visualization Module
"""

import matplotlib.pyplot as plt
import seaborn as sns
from src.config import IMAGES_DIR

# Plot Style
sns.set_style("whitegrid")


def plot_age_distribution(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["Age"], bins=20, kde=True)
    plt.title("Age Distribution")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "age_distribution.png")
    plt.show()
    plt.close()


def plot_income_distribution(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["Income"], bins=30, kde=True)
    plt.title("Income Distribution")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "income_distribution.png")
    plt.show()
    plt.close()


def plot_total_spend_distribution(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["Total_Spend"], bins=30, kde=True)
    plt.title("Total Spend Distribution")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "total_spend_distribution.png")
    plt.show()
    plt.close()


def plot_campaign_response(df):
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x="Response")
    plt.title("Campaign Response")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "campaign_response.png")
    plt.show()
    plt.close()


def plot_country_distribution(df):
    plt.figure(figsize=(8,5))
    sns.countplot(
        data=df,
        y="Country",
        order=df["Country"].value_counts().index
    )
    plt.title("Customers by Country")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "country_distribution.png")
    plt.show()
    plt.close()


def plot_education_distribution(df):
    plt.figure(figsize=(8,5))
    sns.countplot(
        data=df,
        y="Education",
        order=df["Education"].value_counts().index
    )
    plt.title("Education Distribution")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "education_distribution.png")
    plt.show()
    plt.close()


def plot_marital_status(df):
    plt.figure(figsize=(8,5))
    sns.countplot(
        data=df,
        y="Marital_Status",
        order=df["Marital_Status"].value_counts().index
    )
    plt.title("Marital Status")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "marital_status.png")
    plt.show()
    plt.close()


def plot_product_spending(df):

    spending = df[
        [
            "MntWines",
            "MntFruits",
            "MntMeatProducts",
            "MntFishProducts",
            "MntSweetProducts",
            "MntGoldProds",
        ]
    ].sum()

    plt.figure(figsize=(10,5))

    spending.plot(kind="bar")

    plt.title("Product Spending")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "product_spending.png")

    plt.show()

    plt.close()


def plot_purchase_channels(df):

    purchases = df[
        [
            "NumWebPurchases",
            "NumCatalogPurchases",
            "NumStorePurchases",
        ]
    ].sum()

    plt.figure(figsize=(8,5))

    purchases.plot(kind="bar")

    plt.title("Purchase Channels")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "purchase_channels.png")

    plt.show()

    plt.close()


def plot_correlation_heatmap(df):

    plt.figure(figsize=(12,10))

    numeric = df.select_dtypes(include="number")

    sns.heatmap(
        numeric.corr(),
        cmap="coolwarm",
        center=0
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "correlation_heatmap.png")

    plt.show()

    plt.close()


def plot_income_vs_spend(df):

    plt.figure(figsize=(8,5))

    sns.scatterplot(
        data=df,
        x="Income",
        y="Total_Spend",
        alpha=0.5
    )

    plt.title("Income vs Total Spend")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "income_vs_spend.png")

    plt.show()

    plt.close()


def plot_average_spend_ageband(df):

    plt.figure(figsize=(8,5))

    sns.barplot(
        data=df,
        x="Age_Band",
        y="Total_Spend",
    )

    plt.title("Average Spend by Age Band")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "average_spend_ageband.png")

    plt.show()

    plt.close()


def plot_average_spend_country(df):

    plt.figure(figsize=(10,5))

    sns.barplot(
        data=df,
        x="Country",
        y="Total_Spend",
    )

    plt.xticks(rotation=45)

    plt.title("Average Spend by Country")

    plt.tight_layout()

    plt.savefig(IMAGES_DIR / "average_spend_country.png")

    plt.show()

    plt.close()