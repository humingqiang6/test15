import os
import random
import string
from pymongo import MongoClient

# --- Configuration ---
# Replace these with your actual MongoDB connection details if not using localhost
MONGO_HOST = "localhost"
MONGO_PORT = 27017
DATABASE_NAME = "test_db"
COLLECTION_NAME = "test_collection"

def generate_random_filename(ext=".py"):
    """Generates a random filename with the given extension."""
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_string}{ext}"

def create_mongo_insert_script():
    """Creates the content for the MongoDB insert script."""
    script_content = f'''import pymongo

# Connect to MongoDB (adjust connection string as needed)
client = MongoClient('{MONGO_HOST}', {MONGO_PORT})
db = client['{DATABASE_NAME}']
collection = db['{COLLECTION_NAME}']

# Define the document to insert
document = {{
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_insert_id": "auto-generated-by-script"
}}

# Insert the document
result = collection.insert_one(document)

# Print the ID of the inserted document
print(f"Document inserted with ID: {{{{result.inserted_id}}}}")

# Close the connection
client.close()
'''
    return script_content

def main():
    # Generate the script content
    script_code = create_mongo_insert_script()

    # Generate a random filename
    filename = generate_random_filename()

    # Write the script to the randomly named file
    with open(filename, 'w') as f:
        f.write(script_code)

    print(f"Python script created successfully: {{filename}}")

if __name__ == "__main__":
    main()