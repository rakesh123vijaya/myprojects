import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Import Dataset
df = pd.read_excel("retail sales analysis.xlsx")

# Clean column names first
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(' ', '_')
)

# Store original dataset for validation
raw_df = df.copy()

raw_rows = len(raw_df)
raw_sales = raw_df["revenue"].sum()

print("Raw rows:", raw_rows)
print("Raw sales:", raw_sales)


#Dataset First view
print(df.head())
print(df.info())


# =====================================================
# 2. INSPECT ROWS AND COLUMNS
# =====================================================


#Trim/Trailing whitespace
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(' ','_'))
print(df.columns)



#Data set rows and columns count
print(df.shape)


# =====================================================
# 3. CHECK MISSING VALUES
# =====================================================

#missing values
missing_before = df.isnull().sum().sort_values(ascending=False)
print("\n--- Missing Values ---")
print(missing_before)

missing_summary = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing Percentage": (df.isnull().mean() * 100).round(2)
}).sort_values("Missing Percentage", ascending=False)

print("\n--- Missing Value summary---")
print(missing_summary)


# =====================================================
# 4. REMOVE DUPLICATE RECORDS
# =====================================================

#Dataset Duplicate Value Count
# 1. Complete duplicate rows
print("Complete Duplicate Rows:", df.duplicated().sum())

# 2. Column-wise duplicate values
for col in df.columns:
    print(col, ":", df[col].duplicated().sum())

# 3. Duplicate Order IDs
print("Duplicate Order IDs:",
      df['order_id'].duplicated().sum())

# Remove complete duplicate records
df = df.drop_duplicates()

print(
    "Duplicates after cleaning:",
    df.duplicated().sum()
)


# =====================================================
# 5. CLEAN TEXT COLUMNS USING STRING METHODS
# =====================================================

text_columns = df.select_dtypes(
    include="object"
).columns

for col in text_columns:
    df[col] = df[col].str.strip()

print("\n--- Text Columns Cleaned ---")

for col in text_columns:
    print(col, ":", df[col].head().tolist())

# =====================================================
# 6. CREATE CALCULATED COLUMNS IF REQUIRED
# =====================================================
#filter profit and loss
df['profit_status'] = df["profit"].map(
    lambda x: "High Profit" if x >= 1000
    else "Low profit" if x>0
    else "Loss")
print(df[["product_name", "profit", "profit_status"]])

# Calculate New Price
df["New_price"] = df["unit_price"].map(
    lambda x: x*1.10)
print(df[["unit_price", "New_price"]])

# Calculate Sales Tier
df["sale_tier"] = df["revenue"].apply(lambda x: "High" if x>500 else "Regular")
print(df[["revenue", "sale_tier"]])


# =====================================================
# 7. STANDARDIZE PRODUCT NAMES AND CATEGORY NAMES
# =====================================================

# Standardize product category
df["Category"] = (df["product_category"].str.strip().str.title())

# Standardize product names
df["product_name"] = (
    df["product_name"]
    .str.strip()
    .str.title()
)

# Update original category column
df["product_category"] = (
    df["product_category"]
    .str.strip()
    .str.title()
)

print("\n--- Unique Product Categories ---")
print(df["product_category"].unique())

print("\n--- Unique Product Names ---")
print(df["product_name"].unique())


# =====================================================
# 8. CONVERT DATE COLUMNS INTO PROPER DATE FORMAT
# =====================================================

df['order_date'] = pd.to_datetime(
    df['order_date'],
    format='%d/%m/%Y'
)
# Convert to MySQL format
df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')

df["date"] = pd.to_datetime(df["order_date"], errors="coerce")
df['date'] = pd.to_datetime(
    df['date'],
    format='%d/%m/%Y'
)
# Convert to MySQL format
df['date'] = df['date'].dt.strftime('%Y-%m-%d')

print("\nDate Column Data Type:")
print(df["date"].dtype)

# Check invalid dates
print(
    "Invalid Dates:",
    df["date"].isnull().sum()
)

#correct data types
df["sales"] = pd.to_numeric(df["revenue"], errors="coerce")
# Check data types
print("\n--- Data Types Confirmed ---")
print(df.dtypes)



# =====================================================
# 9. IDENTIFY OUTLIERS AND INVESTIGATE THEM
# =====================================================

# IQR Method for Revenue

Q1 = df["revenue"].quantile(0.25)
Q3 = df["revenue"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["revenue"] < lower) |
    (df["revenue"] > upper)
]

print("\n--- Revenue Outlier Detection ---")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower)
print("Upper Limit:", upper)

print("Number of Outliers:", len(outliers))

print(
    outliers[
        ["order_id", "product_name", "revenue"]
    ]
)

# Visualize Outliers

plt.figure(figsize=(10, 5))

sns.boxplot(x=df["revenue"])

plt.title("Revenue Outlier Detection")
plt.xlabel("Revenue")

plt.show()



# =====================================================
# 10. ADDITIONAL DATA QUALITY CHECKS
# =====================================================

# Negative Sales
print(
    "\nNegative Sales Count:",
    (df["revenue"] < 0).sum()
)

# Negative Profit
print(
    "Negative Profit Count:",
    (df["profit"] < 0).sum()
)

# Invalid Quantity
print(
    "Invalid Quantity Count:",
    (df["quantity"] <= 0).sum()
)

# Invalid Unit Price
print(
    "Invalid Unit Price Count:",
    (df["unit_price"] < 0).sum()
)

# Check missing values after cleaning
print(
    "Missing Values After Cleaning:",
    df.isnull().sum().sum()
)


# =====================================================
# 11. CATEGORY SUMMARY
# =====================================================

#category summary
category_summary = df.groupby("product_category")["revenue"].sum()
print("\n--- revenue summary by category---")
print(category_summary)


# =====================================================
# 12. VALIDATION BEFORE AND AFTER CLEANING
# =====================================================

print("\n--- VALIDATION CHECKS ---")

print(
    f"Row Count Before: {raw_rows} | "
    f"Row Count After: {len(df)}"
)

print(
    f"Raw Sales Total: {raw_sales:.2f} | "
    f"Cleaned Sales Total: {df['revenue'].sum():.2f}"
)

print(
    "Duplicate Rows After Cleaning:",
    df.duplicated().sum()
)

print(
    "Negative Sales Count:",
    (df["revenue"] < 0).sum()
)

print(
    "Unique Categories:",
    df["product_category"].unique()
)

print("\nData Types Confirmed:")
print(df.dtypes)


    
# =====================================================
# 12. EXPORT CLEANED DATASET TO CSV
# =====================================================

df.to_csv(
    "cleaned_sales.csv",
    index=False
)

print("\nSuccessfully Saved Cleaned Dataset!")
