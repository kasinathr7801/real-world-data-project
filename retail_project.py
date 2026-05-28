import pandas as pd
import matplotlib.pyplot as plt

# Data directly inside program
data = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone', 'Tablet'],
    'Sales': [50000, 30000, 20000, 45000, 25000, 15000]
}

df = pd.DataFrame(data)

print("\nDATASET:\n")
print(df)

# Total sales
total = df['Sales'].sum()
print("\nTotal Sales =", total)

# Product wise sales
product_sales = df.groupby('Product')['Sales'].sum()

print("\nProduct Sales:\n")
print(product_sales)

# Graph
product_sales.plot(kind='bar')

plt.title("Retail Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Sales")

plt.show()