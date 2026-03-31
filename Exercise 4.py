#Create a scatter plot for toothpaste sales data


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np 


chart_data = pd.read_csv('company_sales_data.csv')


plt.scatter(chart_data.month_number, chart_data.toothpaste)

plt.grid(linewidth=1, linestyle='--')



plt.xticks(chart_data.month_number)
plt.yticks(np.arange(4000, 9000, 1000))
plt.xlabel('Month Number')  
plt.ylabel('Number of Units Sold')
plt.title('Toothpaste Sales Data')

plt.legend(['Toothpaste Sales'], loc='upper left')



plt.show()


