import mysql.connector
from mysql.connector import Error
import uuid

def execute_select_query():
    """
    Connects to a MySQL database and executes a SELECT query.
    Results are printed to the console.
    """
    connection = None
    try:
        # Configuration - Replace these with your database details
        config = {
            'host': 'localhost',  # e.g., 'localhost' or an IP address
            'database': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'port': '3306'  # Default MySQL port
        }

        connection = mysql.connector.connect(**config)

        if connection.is_connected():
            cursor = connection.cursor()
            # Example SELECT query - modify as needed
            select_query = "SELECT * FROM your_table_name LIMIT 10;"
            cursor.execute(select_query)
            records = cursor.fetchall()

            print(f"Query executed: {select_query}")
            print(f"Number of rows fetched: {cursor.rowcount}")
            for row in records:
                print(row)

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed.")

if __name__ == "__main__":
    # Generate a random name for the script (optional, for demonstration)
    random_script_name = f"executed_script_{uuid.uuid4().hex[:8]}.py"
    print(f"This script could be saved with a random name like: {random_script_name}")
    execute_select_query()
