#Create a bar chart of bathing soap sales



import pandas as pd
import matplotlib.pyplot as plt


chart_data = pd.read_csv('company_sales_data.csv')



plt.bar(chart_data.month_number, chart_data.bathingsoap)


plt.xticks(chart_data.month_number)
plt.xlabel('Month Number')
plt.ylabel('Bathing Soap Sold')
plt.title('Bathing Soap Sales Data')
plt.legend(['Bathing Soap Sales'], loc='upper left')

plt.show()