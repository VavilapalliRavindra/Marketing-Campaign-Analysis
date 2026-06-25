/*==========================================================
MARKETING CAMPAIGN ANALYSIS
==========================================================*/


/*==========================================================
CUSTOMER ANALYSIS
==========================================================*/

-- Total Customers
SELECT COUNT(*) AS Total_Customers
FROM marketing_campaign;

-- Average Age
SELECT AVG(Age) AS Average_Age
FROM marketing_campaign;

-- Average Income
SELECT AVG(Income) AS Average_Income
FROM marketing_campaign;

-- Average Spending
SELECT AVG(Total_Spend) AS Average_Spending
FROM marketing_campaign;

-- Customers by Education
SELECT
    Education,
    COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Education
ORDER BY Customers DESC;

-- Customers by Marital Status
SELECT
    Marital_Status,
    COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Marital_Status
ORDER BY Customers DESC;


/*==========================================================
CAMPAIGN ANALYSIS
==========================================================*/

-- Campaign Response Rate
SELECT
ROUND(AVG(Response)*100,2) AS Response_Rate
FROM marketing_campaign;

-- Responders vs Non-Responders
SELECT
Response,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Response;

-- Campaign Response by Country
SELECT
Country,
ROUND(AVG(Response)*100,2) AS Response_Rate
FROM marketing_campaign
GROUP BY Country
ORDER BY Response_Rate DESC;

-- Campaign Response by Education
SELECT
Education,
ROUND(AVG(Response)*100,2) AS Response_Rate
FROM marketing_campaign
GROUP BY Education
ORDER BY Response_Rate DESC;


/*==========================================================
COUNTRY ANALYSIS
==========================================================*/

-- Customers by Country
SELECT
Country,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Country
ORDER BY Customers DESC;

-- Average Income by Country
SELECT
Country,
AVG(Income) AS Average_Income
FROM marketing_campaign
GROUP BY Country
ORDER BY Average_Income DESC;

-- Average Spending by Country
SELECT
Country,
AVG(Total_Spend) AS Average_Spending
FROM marketing_campaign
GROUP BY Country
ORDER BY Average_Spending DESC;


/*==========================================================
PRODUCT ANALYSIS
==========================================================*/

-- Product Revenue
SELECT
SUM(MntWines) AS Wine,
SUM(MntFruits) AS Fruits,
SUM(MntMeatProducts) AS Meat,
SUM(MntFishProducts) AS Fish,
SUM(MntSweetProducts) AS Sweet,
SUM(MntGoldProds) AS Gold
FROM marketing_campaign;

-- Average Product Spending
SELECT
AVG(MntWines) AS Wine,
AVG(MntFruits) AS Fruits,
AVG(MntMeatProducts) AS Meat,
AVG(MntFishProducts) AS Fish,
AVG(MntSweetProducts) AS Sweet,
AVG(MntGoldProds) AS Gold
FROM marketing_campaign;


/*==========================================================
PURCHASE CHANNEL ANALYSIS
==========================================================*/

SELECT
SUM(NumWebPurchases) AS Web_Purchases,
SUM(NumCatalogPurchases) AS Catalog_Purchases,
SUM(NumStorePurchases) AS Store_Purchases
FROM marketing_campaign;

SELECT
AVG(NumWebPurchases) AS Avg_Web,
AVG(NumCatalogPurchases) AS Avg_Catalog,
AVG(NumStorePurchases) AS Avg_Store
FROM marketing_campaign;


/*==========================================================
SEGMENTATION ANALYSIS
==========================================================*/

-- Age Band
SELECT
Age_Band,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Age_Band;

-- Income Band
SELECT
Income_Band,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Income_Band;

-- Family Customers
SELECT
Family_Customer,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Family_Customer;

-- High Income Customers
SELECT
High_Income,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY High_Income;

-- Campaign Responders
SELECT
Campaign_Responder,
COUNT(*) AS Customers
FROM marketing_campaign
GROUP BY Campaign_Responder;


/*==========================================================
TOP CUSTOMERS
==========================================================*/

-- Top 10 Highest Spending Customers
SELECT
ID,
Country,
Income,
Total_Spend
FROM marketing_campaign
ORDER BY Total_Spend DESC
LIMIT 10;

-- Top 10 Highest Income Customers
SELECT
ID,
Country,
Income
FROM marketing_campaign
ORDER BY Income DESC
LIMIT 10;


/*==========================================================
CUSTOMER BEHAVIOUR
==========================================================*/

-- Average Customer Tenure
SELECT
AVG(Customer_Tenure) AS Avg_Tenure
FROM marketing_campaign;

-- Average Purchases
SELECT
AVG(Total_Purchases) AS Avg_Purchases
FROM marketing_campaign;

-- Customers with Highest Purchases
SELECT
ID,
Total_Purchases
FROM marketing_campaign
ORDER BY Total_Purchases DESC
LIMIT 10;


/*==========================================================
ADVANCED ANALYSIS
==========================================================*/

-- Income vs Spending
SELECT
Income,
Total_Spend
FROM marketing_campaign;

-- Spending by Age Band
SELECT
Age_Band,
AVG(Total_Spend) AS Average_Spend
FROM marketing_campaign
GROUP BY Age_Band;

-- Spending by Education
SELECT
Education,
AVG(Total_Spend) AS Average_Spend
FROM marketing_campaign
GROUP BY Education
ORDER BY Average_Spend DESC;

-- Spending by Marital Status
SELECT
Marital_Status,
AVG(Total_Spend) AS Average_Spend
FROM marketing_campaign
GROUP BY Marital_Status
ORDER BY Average_Spend DESC;