import pymongo

# Connect to MongoDB (adjust connection string as needed)
client = MongoClient('localhost', 27017)
db = client['test_db']
collection = db['test_collection']

# Define the document to insert
document = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_insert_id": "auto-generated-by-script"
}

# Insert the document
result = collection.insert_one(document)

# Print the ID of the inserted document
print(f"Document inserted with ID: {{result.inserted_id}}")

# Close the connection
client.close()
