#Create a subplot for bathing soap and facewash sales



import pandas as pd
import matplotlib.pyplot as plt



chart_data = pd.read_csv('company_sales_data.csv')


figures, axes = plt.subplots(2, 1, sharex=True)

axes[0].plot(chart_data.month_number, chart_data.bathingsoap, 'b-o', linewidth=3)
axes[0].set_title('Bathing Soap Sales Data')
axes[1].plot(chart_data.month_number, chart_data.facewash, 'r-o', linewidth=3)
axes[1].set_title('Facewash Sales Data')


plt.xlabel('Month Number')


plt.xticks(chart_data.month_number)


plt.show()