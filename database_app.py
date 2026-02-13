# Task 14: SQLite Database Operations

import sqlite3

DB_NAME = "users.db"

print("=== SQLite Database Demo ===")

# Connect to database
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT UNIQUE
)
""")

print("Table ready.")

# Insert records (parameterized query)
users = [
    ("Suraj", 20, "suraj@gmail.com"),
    ("Amit", 21, "amit@gmail.com"),
    ("Neha", 19, "neha@gmail.com")
]

cursor.executemany(
    "INSERT OR IGNORE INTO users (name, age, email) VALUES (?, ?, ?)",
    users
)

print("Data inserted.")

# Fetch records
print("\n--- All Users ---")
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)

# Update record
cursor.execute(
    "UPDATE users SET age = ? WHERE name = ?",
    (22, "Amit")
)
print("\nUpdated Amit's age.")

# Delete record
cursor.execute(
    "DELETE FROM users WHERE name = ?",
    ("Neha",)
)
print("Deleted Neha.")

# Fetch updated records
print("\n--- Updated Users ---")
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)

# Commit changes
conn.commit()

# Close connection
conn.close()

print("\nDatabase operations completed successfully.")
