import pandas as pd

df = pd.read_csv('Sales Data/sales_data.csv')

# Part 1: Correlation between Units_Sold and Discount
clean_df = df.dropna(subset=['Units_Sold', 'Discount'])
corr_value = clean_df['Units_Sold'].corr(clean_df['Discount'])

print("--- TASK 3: CORRELATION ---")
print("Correlation between Units Sold and Discount:", round(corr_value, 2))

if corr_value > 0.5:
    print("Relationship: Strong Positive Correlation")
elif corr_value > 0:
    print("Relationship: Weak Positive Correlation")
elif corr_value < -0.5:
    print("Relationship: Strong Negative Correlation")
else:
    print("Relationship: Weak Negative Correlation")

# Part 2: Real-world Probability Example
# Example: Probability of randomly selecting an 'Electronics' order from total orders
total_orders = len(df)
electronics_orders = len(df[df['Category'] == 'Electronics'])
prob_electronics = electronics_orders / total_orders

print("\n--- TASK 3: PROBABILITY ---")
print("Total Orders:", total_orders)
print("Electronics Orders:", electronics_orders)
print("Probability of Electronics Order:", round(prob_electronics, 2), f"({round(prob_electronics * 100, 1)}%)")
