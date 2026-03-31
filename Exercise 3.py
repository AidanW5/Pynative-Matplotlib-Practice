#Plot all product sales data



import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


chart_data = pd.read_csv('company_sales_data.csv')

plt.plot(chart_data.month_number, chart_data.facecream, color='blue', label='Face Cream Sales')
plt.plot(chart_data.month_number, chart_data.facewash, color='orange', label='Face Wash Sales')
plt.plot(chart_data.month_number, chart_data.toothpaste, color='green', label='Tooth Paste Sales')
plt.plot(chart_data.month_number, chart_data.bathingsoap, color='red', label='Bathing Soap Sales')
plt.plot(chart_data.month_number, chart_data.shampoo, color='purple', label='Shampoo Sales')
plt.plot(chart_data.month_number, chart_data.moisturizer, color='brown', label='Moisturizer Sales')

plt.xlabel('Month Number')
plt.ylabel('Sold Units Number')
plt.title('Company Sales Data')
plt.legend(loc='upper left')

plt.xticks(chart_data.month_number)
plt.yticks(np.arange(1000, 16000, 2000))
plt.show()