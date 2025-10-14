import mysql.connector
from mysql.connector import Error

def execute_select_query():
    """
    Connects to a MySQL database and executes a SELECT query.
    Replace the connection details and query with your specific information.
    """
    connection = None
    try:
        # Replace these connection details with your actual database information
        connection = mysql.connector.connect(
            host='localhost',  # or your MySQL server IP
            database='your_database_name',
            user='your_username',
            password='your_password'
        )

        if connection.is_connected():
            cursor = connection.cursor()
            # Replace 'your_table' and 'your_columns' with your table and column names
            select_query = "SELECT * FROM your_table LIMIT 10;"
            cursor.execute(select_query)

            # Fetch all results
            records = cursor.fetchall()

            print("Number of rows in table: ", cursor.rowcount)
            for row in records:
                print(row)

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed.")

if __name__ == "__main__":
    execute_select_query()