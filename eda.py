
# EDA project for code alpha
import pandas as pd
import matplotlib.pyplot as plt

data = {
'Medicine': ['Paracetamol', 'Crocin', 'Azithromycin', 'Paracetamol', 'Crocin', 'Vitamin C', 'Paracetamol', 'Azithromycin'],
'City': ['Dubai', 'Dubai', 'Abu Dhabi', 'Sharjah', 'Abu Dhabi', 'Dubai', 'Sharjah', 'Sharjah'],
'Sales': [500, 700, 900, 400, 600, 800, 350, 950],
'Quantity': [50, 70, 30, 40, 60, 80, 35, 32]
}

df = pd.DataFrame(data)
print(df)
print(df.groupby('City')['Sales'].sum())
print(df.groupby('Medicine')['Sales'].sum())

df.groupby('City')['Sales'].sum().plot(kind='bar', color='green')
plt.title('Sales by City')
plt.show()
