from database import get_connection, create_tables
from simulation import generate_sales

create_tables()

conn = get_connection()
df = generate_sales(month=1)

df.to_sql("sales", conn, if_exists="append", index=False)

print("✅ Data inserted successfully!")