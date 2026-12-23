import pandas as pd

# Step 1: Create product data
data = {
    "Product": ["Milk", "Bread", "Rice", "Sugar", "Oil"],
    "Price": [120, 80, 250, 150, 300],
    "Quantity": [10, 20, 5, 8, 4]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Display complete data
print("\nPRODUCT DATA")
print(df)

# Step 4: Display first rows
print("\nFIRST 3 PRODUCTS")
print(df.head(3))

# Step 5: Display last rows
print("\nLAST 2 PRODUCTS")
print(df.tail(2))

# Step 6: Display DataFrame shape
print("\nDATA SHAPE")
print(df.shape)

# Step 7: Display columns
print("\nCOLUMN NAMES")
print(df.columns)

# Step 8: Display data types
print("\nDATA TYPES")
print(df.dtypes)

# Step 9: Display DataFrame information
print("\nDATA INFORMATION")
df.info()

# Step 10: Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())