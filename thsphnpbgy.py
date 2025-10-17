# PyMongo script to insert a document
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
