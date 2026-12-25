import os
import pandas as pd
import matplotlib.pyplot as plt

# Agar 'charts' folder nahi hai toh apne aap bana dega
os.makedirs('charts', exist_ok=True)

df = pd.read_csv('Sales Data/sales_data.csv')
clean_df = df.dropna()

# 1. Line Chart: Monthly Total Sales Trend
monthly_sales = clean_df.groupby('Month', sort=False)['Total_Sales'].sum()
plt.figure(figsize=(8, 4))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o', color='blue')
plt.title('Monthly Total Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.grid(True)
plt.savefig('charts/task5_line_chart.png')
plt.show()

# 2. Bar Chart: Total Sales by Category
cat_sales = clean_df.groupby('Category')['Total_Sales'].sum()
plt.figure(figsize=(6, 4))
plt.bar(cat_sales.index, cat_sales.values, color=['orange', 'green', 'skyblue'])
plt.title('Total Sales by Product Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.savefig('charts/task5_bar_chart.png')
plt.show()

# 3. Pie Chart: Orders Distribution by Region
region_counts = df['Region'].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(region_counts.values, labels=region_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Orders Share by Region')
plt.savefig('charts/task5_pie_chart.png')
plt.show()

# 4. Histogram: Distribution of Unit Price
plt.figure(figsize=(6, 4))
plt.hist(df['Unit_Price'], bins=6, color='purple', edgecolor='black')
plt.title('Distribution of Unit Prices')
plt.xlabel('Unit Price')
plt.ylabel('Frequency')
plt.savefig('charts/task5_histogram.png')
plt.show()

# 5. Scatter Plot: Discount vs Units Sold
plt.figure(figsize=(6, 4))
plt.scatter(clean_df['Discount'], clean_df['Units_Sold'], color='red')
plt.title('Discount vs Units Sold')
plt.xlabel('Discount (%)')
plt.ylabel('Units Sold')
plt.grid(True)
plt.savefig('charts/task5_scatter_plot.png')
plt.show()

print("Task 5 ke saare 5 charts save ho gaye hain!")
