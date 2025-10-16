import pymongo
import random
import string

# Create a random filename
def generate_random_filename():
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Connect to MongoDB (assumes MongoDB is running locally)
try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    
    # Create or connect to a database
    db = client["sample_database"]
    
    # Create or connect to a collection
    collection = db["sample_collection"]
    
    # Create a sample document to insert
    document = {
        "name": "John Doe",
        "age": 30,
        "email": "john.doe@example.com",
        "city": "New York",
        "inserted_at": "2023-01-01"
    }
    
    # Insert the document
    result = collection.insert_one(document)
    print(f"Document inserted with ID: {result.inserted_id}")
    
    # Verify the document was inserted
    inserted_doc = collection.find_one({"_id": result.inserted_id})
    print(f"Inserted document: {inserted_doc}")
    
    # Create the random filename
    random_filename = generate_random_filename()
    
    # Create a new Python script file with the same functionality
    script_content = f'''import pymongo
import random
import string

# Connect to MongoDB
try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client["sample_database"]
    collection = db["sample_collection"]
    
    # Create another sample document
    document = {{
        "name": "Jane Smith",
        "age": 25,
        "email": "jane.smith@example.com",
        "city": "San Francisco",
        "inserted_at": "2023-06-15",
        "random_id": "{random.randint(1000, 9999)}"
    }}
    
    # Insert the document
    result = collection.insert_one(document)
    print(f"Additional document inserted with ID: {{result.inserted_id}}")
    
    # Close the connection
    client.close()
    print("MongoDB connection closed.")
except Exception as e:
    print(f"Error: {{e}}")
'''
    
    # Write the script to the randomly named file
    with open(random_filename, 'w') as file:
        file.write(script_content)
    
    print(f"Script saved to {random_filename}")
    
    # Close the MongoDB connection
    client.close()
    print("MongoDB connection closed.")

except pymongo.errors.ConnectionFailure:
    print("Could not connect to MongoDB. Please ensure MongoDB is running.")
    
    # Create the random filename even if MongoDB connection failed
    random_filename = generate_random_filename()
    
    # Create a new Python script file with PyMongo code (without execution)
    script_content = f'''import pymongo
import random
import string

# Connect to MongoDB
try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client["sample_database"]
    collection = db["sample_collection"]
    
    # Create another sample document
    document = {{
        "name": "Jane Smith",
        "age": 25,
        "email": "jane.smith@example.com",
        "city": "San Francisco",
        "inserted_at": "2023-06-15",
        "random_id": "{random.randint(1000, 9999)}"
    }}
    
    # Insert the document
    result = collection.insert_one(document)
    print(f"Additional document inserted with ID: {{result.inserted_id}}")
    
    # Close the connection
    client.close()
    print("MongoDB connection closed.")
except Exception as e:
    print(f"Error: {{e}}")
'''
    
    # Write the script to the randomly named file
    with open(random_filename, 'w') as file:
        file.write(script_content)
    
    print(f"Script saved to {random_filename}")
except Exception as e:
    print(f"An error occurred: {e}")