
import pandas as pd

# 1. Create DataFrame
data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Keyboard', 'Mouse'],
    'Quantity': [5, 10, 8, 15, 20],
    'Price': [50000, 20000, 15000, 1000, 500]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2 & 3. Calculate Total Sales
df['Total_Sales'] = df['Quantity'] * df['Price']

print("\nDataFrame with Total Sales:")
print(df)

# 4. Find Product with Highest Sales
highest = df.loc[df['Total_Sales'].idxmax()]

print("\nProduct with Highest Sales:")
print(highest)

# 5. Calculate Average Product Price
average = df['Price'].mean()

print("\nAverage Product Price:")
print(average)

# 6. Sort Products in Descending Order
sorted_df = df.sort_values(
    by='Total_Sales',
    ascending=False
)

print("\nSorted DataFrame:")
print(sorted_df)
