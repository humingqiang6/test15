import psycopg2
from psycopg2 import sql

def connect_to_db():
    """Connects to the PostgreSQL database server."""
    conn = None
    try:
        # Connect to the PostgreSQL server
        conn = psycopg2.connect(
            host="localhost",      # or your server's IP/hostname
            database="your_db_name",
            user="your_username",
            password="your_password"
        )
        print("Connected to PostgreSQL database!")
        return conn
    except psycopg2.OperationalError as e:
        print(f"Error connecting to PostgreSQL database: {e}")
        return None

def main():
    connection = connect_to_db()
    if connection:
        cursor = connection.cursor()

        # Example query
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version[0]}")

        cursor.close()
        connection.close()
        print("Database connection closed.")

if __name__ == "__main__":
    main()