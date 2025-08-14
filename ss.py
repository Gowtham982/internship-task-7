import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Connect to existing SQLite database
conn = sqlite3.connect("sales_data.db")

# 2. Run SQL query: Total quantity & revenue per product
query1 = """
SELECT 
    product, 
    SUM(quantity) AS total_qty, 
    SUM(quantity * price) AS revenue 
FROM sales 
GROUP BY product
"""
df_summary = pd.read_sql_query(query1, conn)

# 3. Run SQL query: Overall totals
query2 = """
SELECT 
    SUM(quantity) AS total_qty_all, 
    SUM(quantity * price) AS total_revenue_all
FROM sales
"""
df_totals = pd.read_sql_query(query2, conn)

# 4. Display results
print("=== Sales Summary by Product ===")
print(df_summary.to_string(index=False))
print("\n=== Overall Totals ===")
print(df_totals.to_string(index=False))

# 5. Plot bar chart for revenue
df_summary.plot(kind='bar', x='product', y='revenue', legend=False, color='orange')
plt.ylabel("Revenue")
plt.title("Revenue by Product")
plt.tight_layout()

# Save & show
plt.savefig("sales_chart.png")
plt.show()

# Close connection
conn.close()