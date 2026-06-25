from src.data_loader import load_marketing_data

from src.data_understanding import (
    dataset_shape,
    dataset_info,
    missing_values,
    duplicate_records,
)

from src.preprocessing import preprocess_data, save_processed_data
from src.feature_engineering import feature_engineering
from src.segmentation import segmentation
from src.config import PROCESSED_DATA_DIR
from src.business_insights import generate_business_insights

from src.visualization import (
    plot_age_distribution,
    plot_income_distribution,
    plot_total_spend_distribution,
    plot_campaign_response,
    plot_country_distribution,
    plot_education_distribution,
    plot_marital_status,
    plot_product_spending,
    plot_purchase_channels,
    plot_correlation_heatmap,
    plot_income_vs_spend,
    plot_average_spend_ageband,
    plot_average_spend_country,
)

def main():

    print("=" * 60)
    print("MARKETING CAMPAIGN ANALYSIS")
    print("=" * 60)

    # Load Data
    df = load_marketing_data()

    print("\nOriginal Dataset Shape")
    print(dataset_shape(df))

    # Preprocessing
    df = preprocess_data(df)

    # Feature Engineering
    df = feature_engineering(df)

    # Segmentation
    df = segmentation(df)

    # Save Processed Dataset
    output_file = PROCESSED_DATA_DIR / "marketing_campaign_cleaned.csv"
    save_processed_data(df, output_file)

    print("\nProcessed dataset saved successfully!")
    print(output_file)

    print("\nShape After Cleaning")
    print(dataset_shape(df))

    print("\nDataset Information")
    print(dataset_info(df))

    print("\nMissing Values")
    print(missing_values(df))

    print("\nDuplicate Records")
    print(duplicate_records(df))

    print("\nNew Feature Columns")
    print(
        df[
            [
                "Age",
                "Children",
                "Total_Spend",
                "Total_Purchases",
                "Customer_Tenure",
            ]
        ].head()
    )

    print("\nSegmentation Columns")
    print(
        df[
            [
                "Age_Band",
                "Income_Band",
                "High_Income",
                "Family_Customer",
                "Campaign_Responder",
            ]
        ].head()
    )

    print("\nGenerating Visualizations...")

    print("\nGenerating Visualizations...")
    plot_age_distribution(df)
    plot_income_distribution(df)
    plot_total_spend_distribution(df)
    plot_campaign_response(df)
    plot_country_distribution(df)
    plot_education_distribution(df)
    plot_marital_status(df)
    plot_product_spending(df)
    plot_purchase_channels(df)
    plot_correlation_heatmap(df)
    plot_income_vs_spend(df)
    plot_average_spend_ageband(df)
    plot_average_spend_country(df)
    generate_business_insights(df)

print("\nAll visualizations generated successfully!")

if __name__ == "__main__":
    main()