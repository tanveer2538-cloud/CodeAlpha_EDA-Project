# Visualization for EDA Project
import pandas as pd
import matplotlib.pyplot as plt

data = {
'Medicine': ['Paracetamol', 'Crocin', 'Azithromycin', 'Paracetamol', 'Crocin', 'Vitamin C', 'Paracetamol', 'Azithromycin'],
'City': ['Dubai', 'Dubai', 'Abu Dhabi', 'Sharjah', 'Abu Dhabi', 'Dubai', 'Sharjah', 'Sharjah'],
'Sales': [500, 700, 900, 400, 600, 800, 350, 950],
'Quantity': [50, 70, 30, 40, 60, 80, 35, 32]
}
df = pd.DataFrame(data)

# 1. Sales by City - Bar Chart
plt.figure(figsize=(8,4))
df.groupby('City')['Sales'].sum().plot(kind='bar', color=['green','orange','blue'])
plt.title('Total Sales by City - Dubai, Abu Dhabi, Sharjah')
plt.ylabel('Sales')
plt.show()

# 2. Sales by Medicine - Bar Chart
plt.figure(figsize=(8,4))
df.groupby('Medicine')['Sales'].sum().plot(kind='bar', color='red')
plt.title('Sales by Medicine')
plt.ylabel('Sales')
plt.show()

# 3. Quantity vs Sales - Scatter
plt.figure(figsize=(8,4))
plt.scatter(df['Quantity'], df['Sales'], color='purple', s=100)
plt.title('Quantity vs Sales')
plt.xlabel('Quantity')
plt.ylabel('Sales')
plt.show()

# 4. City Share - Pie Chart
df.groupby('City')['Sales'].sum().plot(kind='pie', autopct='%1.1f%%')
plt.title('Sales Share by City')
plt.show()
