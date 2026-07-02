import pandas as pd

# Load data
df = pd.read_csv("../data/online_retail.csv")

# Remove null values
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Create revenue column
df["total_amount"] = df["Quantity"] * df["UnitPrice"]

# Convert date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Save cleaned data
df.to_csv("../data/cleaned_sales.csv", index=False)

print("ETL completed successfully")
