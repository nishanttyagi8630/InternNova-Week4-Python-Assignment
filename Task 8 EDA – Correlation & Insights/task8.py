import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('Sales Data/sales_data.csv')

print("--- TASK 8: CORRELATION ANALYSIS ---")
num_df = df[['Units_Sold', 'Unit_Price', 'Discount', 'Total_Sales']]
print(num_df.corr().round(2))

print("\n--- CATEGORY PERFORMANCE ---")
print(df.groupby('Category')[['Units_Sold', 'Total_Sales']].sum())

print("\n--- REGION PERFORMANCE ---")
print(df.groupby('Region')['Total_Sales'].sum())

# Supporting Visualization: Category vs Average Discount & Sales
plt.figure(figsize=(7, 4))
sns.barplot(data=df, x='Category', y='Total_Sales', estimator=sum, errorbar=None, palette='viridis')
plt.title('Total Revenue by Category (Cleaned Data)')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue')
plt.savefig('charts/task8_eda_revenue.png')
plt.show()
