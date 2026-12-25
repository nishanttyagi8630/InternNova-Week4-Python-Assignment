import pandas as pd

df = pd.read_csv('Sales Data/sales_data.csv')
prices = df['Unit_Price']

# IQR Method se Outliers nikalna
Q1 = prices.quantile(0.25)
Q3 = prices.quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[(prices < lower_limit) | (prices > upper_limit)]

print("--- TASK 4: OUTLIER DETECTION ---")
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Number of Outliers found:", len(outliers))
print(outliers[['Order_ID', 'Category', 'Unit_Price']])
