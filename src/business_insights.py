"""
Business Insights Module
"""

def generate_business_insights(df):

    print("=" * 60)
    print("BUSINESS INSIGHTS")
    print("=" * 60)

    print(f"\nTotal Customers : {len(df):,}")

    print(f"\nAverage Income : {df['Income'].mean():,.2f}")

    print(f"\nAverage Spending : {df['Total_Spend'].mean():,.2f}")

    print(f"\nHighest Spending Country :")
    print(df.groupby("Country")["Total_Spend"].mean().sort_values(ascending=False).head(1))

    print(f"\nCampaign Response Rate :")
    print(round(df["Response"].mean()*100,2),"%")

    print("\nTop Education Group")
    print(df["Education"].value_counts().head())

    print("\nTop Marital Status")
    print(df["Marital_Status"].value_counts().head())

    print("\nHighest Revenue Product")

    spending=df[
        [
            "MntWines",
            "MntFruits",
            "MntMeatProducts",
            "MntFishProducts",
            "MntSweetProducts",
            "MntGoldProds"
        ]
    ].sum()

    print(spending.sort_values(ascending=False))