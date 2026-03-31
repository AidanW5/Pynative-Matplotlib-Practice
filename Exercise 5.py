#Create a bar chart for face cream and facewash sales data



import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



chart_data = pd.read_csv('company_sales_data.csv')




plt.bar(chart_data.month_number-0.15, chart_data.facecream, width=0.25,color='blue', label='Face Cream Sales')
plt.bar(chart_data.month_number+0.15, chart_data.facewash, width=0.25, color='orange', label='Face Wash Sales')

plt.xticks(chart_data.month_number)
plt.yticks(np.arange(500, 5000, 500))

plt.xlabel('Month Number')
plt.ylabel('Number of Units Sold')
plt.title('Face Cream and Face Wash Sales Data')   
plt.legend(loc='upper left')


plt.show()