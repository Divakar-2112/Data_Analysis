import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('data.csv')

# Display the first few rows of the dataset
print("First 5 rows of the dataset:")
print(df.head())

# Check for missing values
print("Missing values (NAN) in each column:")
print(df.isna().sum())

# Productwise total sales
sales_report = df.groupby("Product")['Sales'].sum()
print("\n Product-wise total sales:")
print(sales_report)

# Chart visualization of product-wise total sales
plt.figure(figsize=(13, 7))
sales_report.plot(kind='bar')
plt.title('Product-wise Total Sales')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.show()

# Monthwise  total sales
product_by_month = df.groupby("Month")['Sales'].sum()
print("\n Month-wise total sales:")
print(product_by_month)

# Chart visualization of month-wise total sales
plt.figure(figsize=(13, 7))
product_by_month.plot(kind='bar', color='lightgreen')
plt.title('Month-wise Total Sales')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.show()

# Yearwise total sales
product_by_year = df.groupby("Year")['Sales'].sum()
print("\n Year-wise total sales:")
print(product_by_year)

# Chart visualization of year-wise total sales
plt.figure(figsize=(13, 7))
product_by_year.plot(kind='bar', color='salmon')
plt.title('Year-wise Total Sales')
plt.xlabel('Year')
plt.ylabel('Total Sales')
plt.show()

# Filter entries with sales greater than or equal to 3000
filtered_data = df[df['Sales'] >= 3000]
print("\n Entries with sales greater than 3000:")
print(filtered_data)