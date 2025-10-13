import psycopg2
from psycopg2 import sql

def connect_to_db():
  """Connects to a PostgreSQL database using psycopg2."""
  try:
    # Connection parameters - replace these with your actual database details
    connection_params = {
        'host': 'localhost',      # e.g., 'localhost', '127.0.0.1', or a remote IP
        'database': 'your_db_name',
        'user': 'your_username',
        'password': 'your_password',
        'port': '5432'            # Default PostgreSQL port
    }

    # Attempt to establish a connection
    connection = psycopg2.connect(**connection_params)
    print("Successfully connected to PostgreSQL database!")
    return connection

  except psycopg2.OperationalError as e:
    print(f"Error connecting to PostgreSQL database: {e}")
    return None
  except psycopg2.Error as e:
    print(f"An error occurred: {e}")
    return None

def main():
  """Main function to demonstrate the connection."""
  conn = connect_to_db()
  if conn:
    # Example: Create a cursor and execute a simple query
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    db_version = cursor.fetchone()
    print(f"PostgreSQL database version: {db_version[0]}")

    # Close the cursor and connection
    cursor.close()
    conn.close()
    print("Connection closed.")

if __name__ == "__main__":
  main()