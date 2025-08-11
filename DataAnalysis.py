
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('sales_data.csv')

print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

sales_by_product = df.groupby('Product')['Sales'].sum().reset_index()

print("\nTotal Sales by Product:")
print(sales_by_product)

plt.figure(figsize=(8,5))
plt.bar(sales_by_product['Product'], sales_by_product['Sales'], color='skyblue')
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

sales_by_region = df.groupby('Region')['Sales'].sum().reset_index()

plt.figure(figsize=(8,5))
plt.bar(sales_by_region['Region'], sales_by_region['Sales'], color='orange')
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
