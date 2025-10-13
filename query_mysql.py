import mysql.connector
import os
import uuid

# Generate a random filename for the output
random_filename = f"query_results_{uuid.uuid4().hex}.txt"

# Database configuration (these should ideally be environment variables)
config = {
    'user': os.getenv('DB_USER', 'your_username'),
    'password': os.getenv('DB_PASSWORD', 'your_password'),
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'your_database'),
    'raise_on_warnings': True
}

try:
    # Establish the connection
    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor()

    # Example SELECT query - replace this with your actual query
    query = "SELECT * FROM your_table LIMIT 5;"
    cursor.execute(query)

    # Fetch all results
    results = cursor.fetchall()

    # Print results to the randomly named file
    with open(random_filename, 'w') as f:
        for row in results:
            f.write(str(row) + '\n')

    print(f"Query results saved to {random_filename}")

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    # Close connections
    if 'cursor' in locals():
        cursor.close()
    if 'cnx' in locals() and cnx.is_connected():
        cnx.close()
        print("MySQL connection is closed")