#Use a pie chart to display total profit per product



import pandas as pd
import matplotlib.pyplot as plt



chart_data = pd.read_csv('company_sales_data.csv')


labels = ['Face Cream', 'Face Wash', 'Toothpaste', 'Bathing Soap', 'Shampoo', 'Moisturizer']

sales_data = [chart_data.facecream.sum(), chart_data.facewash.sum(), chart_data.toothpaste.sum(), chart_data.bathingsoap.sum(), 
              chart_data.shampoo.sum(), chart_data.moisturizer.sum()]

plt.pie(sales_data, labels=labels, autopct='%1.1f%%')

plt.title('Total Profit Per Product')

plt.show()