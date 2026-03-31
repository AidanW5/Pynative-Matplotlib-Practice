#Show the total profit for each month using a histogram


import pandas as pd
import matplotlib.pyplot as plt




chart_data = pd.read_csv('company_sales_data.csv')

bins = [100000, 200000, 300000, 400000, 500000]

plt.hist(chart_data['total_profit'], bins=bins, color='blue', edgecolor='black')

plt.title('Profit Per Month')
plt.xlabel('Profit Range')
plt.ylabel('Frequency')

plt.show()