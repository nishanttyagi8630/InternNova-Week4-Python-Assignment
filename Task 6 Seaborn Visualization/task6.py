import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('Sales Data/sales_data.csv')
clean_df = df.dropna()

# 1. Count Plot: Number of Orders per Category
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x='Category', palette='Set2')
plt.title('Number of Orders by Category')
plt.xlabel('Category')
plt.ylabel('Order Count')
plt.savefig('charts/task6_countplot.png')
plt.show()

# 2. Box Plot: Unit Price Distribution by Category
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x='Category', y='Unit_Price', palette='pastel')
plt.title('Unit Price Range by Category')
plt.xlabel('Category')
plt.ylabel('Unit Price')
plt.savefig('charts/task6_boxplot.png')
plt.show()

# 3. Heatmap: Correlation Matrix
plt.figure(figsize=(6, 4))
num_cols = clean_df[['Units_Sold', 'Discount', 'Unit_Price', 'Total_Sales']]
sns.heatmap(num_cols.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap of Sales Data')
plt.savefig('charts/task6_heatmap.png')
plt.show()

# 4. Pair Plot: Pairwise Relationships
pair_fig = sns.pairplot(clean_df[['Units_Sold', 'Discount', 'Unit_Price', 'Total_Sales']])
pair_fig.fig.suptitle('Pair Plot of Numerical Variables', y=1.02)
plt.savefig('charts/task6_pairplot.png')
plt.show()

print("Task 6 ke saare 4 charts save ho gaye hain!")
