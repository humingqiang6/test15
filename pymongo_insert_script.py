import random
import string
from pymongo import MongoClient

def generate_random_filename():
    """Generate a random filename with .py extension."""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(10))
    return f"{random_name}.py"

def insert_document():
    """Connect to MongoDB and insert a sample document."""
    try:
        # Connect to MongoDB (assumes MongoDB is running locally)
        client = MongoClient('mongodb://localhost:27017/')
        
        # Create/use a database
        db = client['sample_db']
        
        # Create/use a collection
        collection = db['sample_collection']
        
        # Create a sample document
        sample_document = {
            "name": "John Doe",
            "age": 30,
            "email": "john.doe@example.com",
            "city": "New York",
            "timestamp": "2023-01-01T00:00:00Z"
        }
        
        # Insert the document
        result = collection.insert_one(sample_document)
        
        print(f"Document inserted with ID: {result.inserted_id}")
        
        # Close the connection
        client.close()
        
        return result.inserted_id
        
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # Insert a document
    inserted_id = insert_document()
    
    # Generate a random filename regardless of MongoDB connection status
    random_filename = generate_random_filename()
    print(f"Random filename generated: {random_filename}")
    
    # Create the Python script file with PyMongo code
    script_content = '''# PyMongo script to insert a document
from pymongo import MongoClient

# Connect to MongoDB (assumes MongoDB is running locally)
client = MongoClient('mongodb://localhost:27017/')

# Create/use a database
db = client['sample_db']

# Create/use a collection
collection = db['sample_collection']

# Create a sample document
document = {
    "name": "Jane Smith",
    "age": 25,
    "email": "jane.smith@example.com",
    "city": "San Francisco",
    "timestamp": "2023-01-01T00:00:00Z"
}

# Insert the document
result = collection.insert_one(document)

print(f"Document inserted with ID: {{result.inserted_id}}")

# Close the connection
client.close()
'''
    
    # Write the script to the randomly named file
    with open(random_filename, 'w') as file:
        file.write(script_content)
    
    print(f"Python script saved as {random_filename}")
    
    if inserted_id:
        print("Document inserted successfully!")
    else:
        print("Failed to insert document to MongoDB, but the script file was created.")