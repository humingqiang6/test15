import psycopg2
from psycopg2 import sql

def connect_to_db():
    """Connects to the PostgreSQL database."""
    try:
        # Connection parameters - replace these with your actual database details
        connection_params = {
            'host': 'localhost',      # e.g., 'localhost' or an IP address
            'database': 'your_db',    # your database name
            'user': 'your_user',      # your database username
            'password': 'your_pass',  # your database password
            'port': '5432'            # default PostgreSQL port
        }

        connection = psycopg2.connect(**connection_params)
        cursor = connection.cursor()

        print("Connected to PostgreSQL database!")
        # Example query
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL version: {db_version[0]}")

        cursor.close()
        connection.close()
        print("PostgreSQL connection is closed.")

    except psycopg2.OperationalError as e:
        print(f"Error connecting to PostgreSQL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    connect_to_db()