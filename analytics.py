import pandas as pd
from database import get_connection

conn = get_connection()

# Load new tables
transactions = pd.read_sql("SELECT * FROM transactions", conn)
items = pd.read_sql("SELECT * FROM transaction_items", conn)

# 💰 Total Revenue
print("Total Revenue:", transactions["total_amount"].sum())

# 📦 Total Units
print("\nTotal Units Sold:", items["quantity"].sum())

# 📊 Top Phones
phone_df = items[items["category"] == "phone"]

print("\nTop Models:\n",
      phone_df.groupby("item_name")["quantity"]
      .sum()
      .sort_values(ascending=False))

# 📊 Category Revenue
print("\nRevenue by Category:\n",
      items.groupby("category")["price"].sum())