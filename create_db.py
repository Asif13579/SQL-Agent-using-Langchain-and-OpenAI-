import sqlite3

conn=sqlite3.connect("company.db")

cursor=conn.cursor()

cursor.execute("DROP table if exists employees")

cursor.execute("""
CREATE TABLE employees(
        id INTEGER PRIMARY KEY,
        name TEXT,
        department TEXT,
        salary INTEGER
)
""")

cursor.executemany(
    "INSERT INTO employees (name,department,salary) values(?,?,?)",
    [ 
        ("John","IT",90000),
        ("Alice","HR",70000),
        ("Bob", "IT", 120000),
        ("David", "Finance", 85000)
    ]
)

conn.commit()
conn.close()

print("Database created")
