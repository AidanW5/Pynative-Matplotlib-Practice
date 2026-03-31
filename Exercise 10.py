#Create a stackplot for all sales data



import pandas as pd
import matplotlib.pyplot as plt



chart_data = pd.read_csv('company_sales_data.csv')


plt.stackplot(chart_data['month_number'], chart_data['facecream'],chart_data['facewash'], chart_data['toothpaste'], chart_data['bathingsoap'], 
              chart_data['shampoo'], chart_data['moisturizer'], labels=['Face Cream','Face Wash', 'Toothpaste', 'Bathing Soap',  'Shampoo', 
                                                                        'Moisturizer'])


plt.title('Product Sales Data')
plt.xlabel('Month Number')
plt.ylabel('Units Sold')

plt.xticks(chart_data.month_number)

plt.legend(loc='upper left')


plt.show()