import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123"
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS expense_tracker")
cursor.execute("USE expense_tracker")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id         INT AUTO_INCREMENT PRIMARY KEY,
        title      VARCHAR(100),
        amount     DECIMAL(10,2),
        category   VARCHAR(50),
        date       DATE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")
conn.commit()
conn.close()
print("Database aur table ready!")