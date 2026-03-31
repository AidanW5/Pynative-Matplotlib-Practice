'''
Make the following changes to the graph:
1. Line-style dotted and line-color red
2. Show legend at lower right 
3. x label name = Month Number
4. y label name = Sold Units Number
5. Add a circle marker
6. Line marker color as read
7. Line width should be 3
'''



import pandas as pd
import matplotlib.pyplot as plt


chart_data = pd.read_csv('company_sales_data.csv')

plt.plot(chart_data['month_number'], chart_data['total_profit'], color='red', marker='o', linestyle='--', linewidth=3, markerfacecolor='black', markeredgecolor='red')

plt.xticks(chart_data.month_number)

plt.xlabel('Month Number')
plt.ylabel('Sold Units Number')
plt.title('Company Sales Data')

plt.legend(['Total Profit'], loc='lower right')

plt.show()