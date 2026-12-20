
import sqlite3

con = sqlite3.connect("salesDB/sale.db")
cursor = con.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER,
    price REAL,
    sale_date DATE
)
""")

# Insert sample records
sales_data = [
    ("Rahul", "Laptop", 1, 55000, "2026-12-01"),
    ("Amit", "Mobile", 2, 15000, "2026-12-02"),
    ("Priya", "Keyboard", 3, 1200, "2026-12-03"),
    ("Neha", "Mouse", 2, 800, "2026-12-04"),
    ("Rahul", "Monitor", 1, 12000, "2026-12-05"),
    ("Amit", "Laptop", 1, 55000, "2026-12-06"),
    ("Priya", "Mobile", 1, 18000, "2026-12-07"),
    ("Neha", "Keyboard", 2, 1500, "2026-12-08"),
]

cursor.executemany("""
INSERT INTO sales
(customer_name, product_name, quantity, price, sale_date)
VALUES (?, ?, ?, ?, ?)
""", sales_data)

con.commit()

# Fetch records
cursor.execute("SELECT * FROM sales")

for row in cursor.fetchall():
    print(row)

con.close()
