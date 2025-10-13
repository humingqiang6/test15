import psycopg2
from psycopg2 import sql

def connect_to_db():
  """Connects to the PostgreSQL database."""
  try:
    # Replace these connection details with your actual database credentials
    connection = psycopg2.connect(
        host="localhost",      # e.g., "localhost", "127.0.0.1", or a remote address
        database="your_db_name",
        user="your_username",
        password="your_password",
        port=5432              # Default PostgreSQL port
    )
    print("Successfully connected to PostgreSQL!")
    return connection
  except psycopg2.OperationalError as e:
    print(f"Error connecting to PostgreSQL: {e}")
    return None

def main():
  """Main function to demonstrate the connection."""
  conn = connect_to_db()
  if conn:
    # Example: Create a cursor and execute a simple query
    cursor = conn.cursor()
    cursor.execute('SELECT version();')
    db_version = cursor.fetchone()
    print(f"PostgreSQL Database version: {db_version}")
    
    # Close the cursor and connection
    cursor.close()
    conn.close()
    print("PostgreSQL connection is closed.")

if __name__ == "__main__":
  main()