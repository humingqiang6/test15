import random
import string
from pymongo import MongoClient

# --- Configuration ---
MONGO_URI = "mongodb://localhost:27017/"  # Adjust if your MongoDB is elsewhere
DATABASE_NAME = "test_db"
COLLECTION_NAME = "test_collection"

def generate_random_filename(length=10):
    """Generates a random filename with a .py extension."""
    letters = string.ascii_lowercase + string.digits
    random_part = ''.join(random.choice(letters) for i in range(length))
    return f"{random_part}.py"

def insert_document_and_save_script():
    """Connects to MongoDB, inserts a document, and saves this script with a random name."""
    try:
        # Connect to MongoDB
        client = MongoClient(MONGO_URI)
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]

        # Document to insert
        document = {
            "name": "John Doe",
            "age": 30,
            "city": "New York",
            "inserted_at": "2025-10-14T10:00:00Z"  # Example timestamp
        }

        # Insert the document
        result = collection.insert_one(document)
        print(f"Document inserted with ID: {result.inserted_id}")

        # Generate a random filename for this script
        random_filename = generate_random_filename()

        # Read the current script content
        with open(__file__, 'r') as f:
            script_content = f.read()

        # Write the script content to the new file
        with open(random_filename, 'w') as f:
            f.write(script_content)

        print(f"Script saved to {random_filename}")

        # Close the MongoDB connection
        client.close()

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document_and_save_script()
