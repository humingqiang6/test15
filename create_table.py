import sqlite3
import random
import string

# Generate a random table name
def random_table_name():
    return 'table_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))

# Create and connect to SQLite database (in-memory for this example)
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Generate a random table name
table_name = random_table_name()
print(f"Creating table: {table_name}")

# Create the table
create_table_sql = f'''
CREATE TABLE {table_name} (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    value REAL
);
'''
cursor.execute(create_table_sql)

# Commit the changes and close the connection
conn.commit()
print(f"Table '{table_name}' created successfully!")

# Optional: Insert a sample record
cursor.execute(f"INSERT INTO {table_name} (name, value) VALUES (?, ?)", ("Sample", 123.45))
conn.commit()

# Query the table to confirm
cursor.execute(f"SELECT * FROM {table_name}")
rows = cursor.fetchall()
print("Sample data in the table:")
for row in rows:
    print(row)

conn.close()