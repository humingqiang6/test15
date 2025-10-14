import random
import string
from pymongo import MongoClient

# --- Configuration ---
# Replace these with your actual MongoDB connection details
MONGO_URI = "mongodb://localhost:27017/"  # Example URI for local MongoDB
DATABASE_NAME = "test_database"
COLLECTION_NAME = "test_collection"

# --- Document to Insert ---
document_to_insert = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": ''.join(random.choices(string.ascii_letters + string.digits, k=8))  # Add a random ID for uniqueness
}

# --- Main Execution ---
try:
    # 1. Connect to MongoDB
    print("Connecting to MongoDB...")
    client = MongoClient(MONGO_URI)

    # 2. Access the database and collection
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]

    # 3. Insert the document
    print(f"Inserting document into {DATABASE_NAME}.{COLLECTION_NAME}...")
    result = collection.insert_one(document_to_insert)

    # 4. Report the result
    if result.inserted_id:
        print(f"Document inserted successfully with ID: {result.inserted_id}")
    else:
        print("Document insertion failed.")

    # 5. Close the connection
    client.close()
    print("Connection closed.")

except Exception as e:
    print(f"An error occurred: {e}")
