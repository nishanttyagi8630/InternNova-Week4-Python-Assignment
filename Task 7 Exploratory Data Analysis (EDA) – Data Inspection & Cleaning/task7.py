import pandas as pd

df = pd.read_csv('Sales Data/sales_data.csv')

print("=========================================")
print("   BEFORE CLEANING - DATA INSPECTION     ")
print("=========================================")
print("Shape (Rows, Columns):", df.shape)
print("\nColumn Names:", list(df.columns))
print("\nData Types & Info:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values per Column:")
print(df.isnull().sum())

# Duplicate rows check karna (Order_ID ko chhod kar baaki values match karein)
duplicates_count = df.duplicated(subset=['Month', 'Category', 'Region', 'Unit_Price', 'Discount']).sum()
print("\nDuplicate Records Found:", duplicates_count)

# --- DATA CLEANING ---
# 1. Missing values ko column ke median se fill karna
df['Units_Sold'] = df['Units_Sold'].fillna(df['Units_Sold'].median())

# 2. Total_Sales ko wapas sahi calculate karna
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

# 3. Duplicate records hatana
df_cleaned = df.drop_duplicates(subset=['Month', 'Category', 'Region', 'Unit_Price', 'Discount']).copy()

print("\n=========================================")
print("   AFTER CLEANING - VERIFICATION         ")
print("=========================================")
print("New Shape (Rows, Columns):", df_cleaned.shape)
print("\nMissing Values After Cleaning:")
print(df_cleaned.isnull().sum())
print("\nCleaned Dataset Preview:")
print(df_cleaned.head(10))

# Cleaned file save karna Task 8 ke liye
df_cleaned.to_csv('cleaned_sales_data.csv', index=False)
print("\ncleaned_sales_data.csv successfully save ho gayi!")
