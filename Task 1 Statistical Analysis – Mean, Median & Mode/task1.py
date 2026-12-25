import pandas as pd
import numpy as np
import statistics as stats

df = pd.read_csv('Sales Data/sales_data.csv')
prices = df['Unit_Price']

mean_val = np.mean(prices)
median_val = np.median(prices)
mode_val = stats.mode(prices)

print("--- TASK 1: MEAN, MEDIAN & MODE ---")
print("Mean Price:", round(mean_val, 2))
print("Median Price:", median_val)
print("Mode Price:", mode_val)
