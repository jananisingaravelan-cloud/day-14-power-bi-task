import pandas as pd

# ==========================
# LOAD DATA
# ==========================

orders = pd.read_csv("Capstone Orders.csv")
customers = pd.read_csv("Capstone Customers.csv")

# ==========================
# CHECK DATA
# ==========================

# Remove duplicate OrderID
orders = orders.drop_duplicates(subset="OrderID")

# Remove rows with blank Sales or Profit
orders = orders.dropna(subset=["Sales", "Profit"])

# Remove negative quantity
orders = orders[orders["Quantity"] > 0]

# Remove duplicate CustomerID
customers = customers.drop_duplicates(subset="CustomerID")

# Remove rows with blank Region or Segment
customers = customers.dropna(subset=["Region", "Segment"])

# Clean Region
customers["Region"] = customers["Region"].str.strip().str.title()

df = pd.merge(
    orders,
    customers,
    on="CustomerID",
    how="inner"
)

south_sales = df[df["Region"] == "South"]["Sales"].sum()

print("South Total Sales:", round(south_sales, 2))