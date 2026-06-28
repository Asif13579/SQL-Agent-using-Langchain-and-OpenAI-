import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:")
print(cursor.fetchall())

# Show schema
cursor.execute("""
SELECT sql
FROM sqlite_master
WHERE type='table'
AND name='employees';
""")
print("\nSchema:")
print(cursor.fetchone())

# Show data
cursor.execute("SELECT * FROM employees")
print("\nRows:")
for row in cursor.fetchall():
    print(row)

conn.close()