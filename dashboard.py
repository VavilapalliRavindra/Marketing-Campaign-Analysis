import streamlit as st
import pandas as pd
import plotly.express as px
from src.config import PROCESSED_DATA_DIR

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------

st.set_page_config(
    page_title="Marketing Campaign Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------
# LOAD DATA
# ----------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(
        PROCESSED_DATA_DIR / "marketing_campaign_cleaned.csv"
    )

df = load_data()

# ----------------------------------------------------
# HEADER
# ----------------------------------------------------

st.markdown(
    """
    <h1 style='text-align:center;color:#0E6EFD;'>
    📊 Marketing Campaign Analysis Dashboard
    </h1>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <h4 style='text-align:center;color:gray;'>
    Customer Segmentation | Campaign Performance | Business Insights
    </h4>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------

st.sidebar.title("📂 Dashboard Filters")

country = st.sidebar.multiselect(
    "Country",
    sorted(df["Country"].unique()),
    default=sorted(df["Country"].unique()),
)

education = st.sidebar.multiselect(
    "Education",
    sorted(df["Education"].unique()),
    default=sorted(df["Education"].unique()),
)

marital = st.sidebar.multiselect(
    "Marital Status",
    sorted(df["Marital_Status"].unique()),
    default=sorted(df["Marital_Status"].unique()),
)

age_band = st.sidebar.multiselect(
    "Age Band",
    sorted(df["Age_Band"].unique()),
    default=sorted(df["Age_Band"].unique()),
)

income_band = st.sidebar.multiselect(
    "Income Band",
    sorted(df["Income_Band"].unique()),
    default=sorted(df["Income_Band"].unique()),
)

# ----------------------------------------------------
# FILTER DATA
# ----------------------------------------------------

filtered = df[
    (df["Country"].isin(country))
    & (df["Education"].isin(education))
    & (df["Marital_Status"].isin(marital))
    & (df["Age_Band"].isin(age_band))
    & (df["Income_Band"].isin(income_band))
]

# ----------------------------------------------------
# KPI CARDS
# ----------------------------------------------------

st.subheader("📈 Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Customers",
    f"{len(filtered):,}",
)

c2.metric(
    "Average Income",
    f"${filtered['Income'].mean():,.0f}",
)

c3.metric(
    "Average Spend",
    f"${filtered['Total_Spend'].mean():,.0f}",
)

response = filtered["Response"].mean() * 100

c4.metric(
    "Response Rate",
    f"{response:.2f}%",
)

st.success(
    f"Showing **{len(filtered):,}** customers after applying filters."
)

st.markdown("---")

# ----------------------------------------------------
# ROW 1
# ----------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="Age",
        nbins=20,
        title="Age Distribution",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.histogram(
        filtered,
        x="Income",
        nbins=30,
        title="Income Distribution",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# ROW 2
# ----------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="Response",
        color="Response",
        title="Campaign Response",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    country_df = (
        filtered["Country"]
        .value_counts()
        .reset_index()
    )

    country_df.columns = ["Country", "Customers"]

    fig = px.bar(
        country_df,
        x="Country",
        y="Customers",
        title="Customers by Country",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# ROW 3
# ----------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    spending = filtered[
        [
            "MntWines",
            "MntFruits",
            "MntMeatProducts",
            "MntFishProducts",
            "MntSweetProducts",
            "MntGoldProds",
        ]
    ].sum()

    spending = spending.reset_index()

    spending.columns = ["Product", "Amount"]

    fig = px.bar(
        spending,
        x="Product",
        y="Amount",
        title="Product Spending",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    purchase = filtered[
        [
            "NumWebPurchases",
            "NumCatalogPurchases",
            "NumStorePurchases",
        ]
    ].sum()

    purchase = purchase.reset_index()

    purchase.columns = ["Channel", "Purchases"]

    fig = px.pie(
        purchase,
        names="Channel",
        values="Purchases",
        title="Purchase Channels",
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# ROW 4
# ----------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    fig = px.scatter(
        filtered,
        x="Income",
        y="Total_Spend",
        color="Country",
        title="Income vs Total Spend",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    avg_spend = (
        filtered.groupby("Age_Band")["Total_Spend"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        avg_spend,
        x="Age_Band",
        y="Total_Spend",
        title="Average Spend by Age Band",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------
# DATA TABLE
# ----------------------------------------------------

st.markdown("---")

st.subheader("📋 Processed Dataset")

st.dataframe(
    filtered,
    use_container_width=True,
    height=500,
)

# ----------------------------------------------------
# DOWNLOAD BUTTON
# ----------------------------------------------------

csv = filtered.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name="marketing_campaign_filtered.csv",
    mime="text/csv",
)

# ----------------------------------------------------
# FOOTER
# ----------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <center>
    <h4>Marketing Campaign Analysis Dashboard</h4>
    <p>Built with ❤️ using Python, Streamlit, Plotly, Pandas and SQL</p>
    </center>
    """,
    unsafe_allow_html=True,
)