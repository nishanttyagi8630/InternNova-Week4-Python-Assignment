import pandas as pd
import numpy as np

df = pd.read_csv('Sales Data/sales_data.csv')
prices = df['Unit_Price']

variance_val = np.var(prices)
std_dev_val = np.std(prices)

print("--- TASK 2: VARIANCE & STANDARD DEVIATION ---")
print("Variance:", round(variance_val, 2))
print("Standard Deviation:", round(std_dev_val, 2))
