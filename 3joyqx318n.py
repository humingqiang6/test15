import psycopg2
from psycopg2 import sql
import sys

def connect_to_postgres():
    """
    Connect to a PostgreSQL database using psycopg2
    """
    try:
        # Connection parameters - replace these with your actual database credentials
        connection = psycopg2.connect(
            host="localhost",          # Database host
            database="your_database",  # Database name
            user="your_username",      # Database user
            password="your_password",  # Database password
            port="5432"               # Database port (default is 5432)
        )
        
        
        print("Successfully connected to PostgreSQL!")
        
        # Create a cursor object
        cursor = connection.cursor()
        
        # Example: Execute a simple query to get PostgreSQL version
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL Database version: {db_version}")
        
        return connection, cursor
        
    except psycopg2.Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
        sys.exit(1)

def close_connection(connection, cursor):
    """
    Close the database connection and cursor
    """
    if cursor:
        cursor.close()
    if connection:
        connection.close()
    print("PostgreSQL connection closed.")

def main():
    """
    Main function to demonstrate PostgreSQL connection
    """
    connection = None
    cursor = None
    
    try:
        # Connect to PostgreSQL
        connection, cursor = connect_to_postgres()
        
        # Add your database operations here
        
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Close the connection
        close_connection(connection, cursor)

if __name__ == "__main__":
    main()
