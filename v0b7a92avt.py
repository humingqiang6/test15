import pymongo
import random
import string

# Connect to MongoDB
try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client["sample_database"]
    collection = db["sample_collection"]
    
    # Create another sample document
    document = {
        "name": "Jane Smith",
        "age": 25,
        "email": "jane.smith@example.com",
        "city": "San Francisco",
        "inserted_at": "2023-06-15",
        "random_id": "4496"
    }
    
    # Insert the document
    result = collection.insert_one(document)
    print(f"Additional document inserted with ID: {result.inserted_id}")
    
    # Close the connection
    client.close()
    print("MongoDB connection closed.")
except Exception as e:
    print(f"Error: {e}")
