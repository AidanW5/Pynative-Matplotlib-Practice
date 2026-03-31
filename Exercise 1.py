#Read total profit of all months and present it using a line graph


import pandas as pd
import matplotlib.pyplot as plt




chart_data = pd.read_csv('company_sales_data.csv')


plt.plot(chart_data['month_number'], chart_data['total_profit'])

plt.xticks(chart_data.month_number)

plt.xlabel('Month Number')
plt.ylabel('Total Profit')
plt.title('Company Sales Data')
plt.show()