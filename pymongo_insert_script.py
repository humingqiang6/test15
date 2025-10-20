import pymongo
import random
import string

# Create a random filename for the output
def generate_random_filename():
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Sample script content that uses PyMongo to insert a document
script_content = '''
import pymongo

# Connect to MongoDB (assuming it's running locally on default port 27017)
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Create or access a database
db = client["sample_database"]

# Create or access a collection
collection = db["sample_collection"]

# Document to insert
document = {
    "name": "John Doe",
    "age": 35,
    "city": "New York",
    "occupation": "Engineer"
}

# Insert the document
result = collection.insert_one(document)

print(f"Document inserted with ID: {result.inserted_id}")

# Close the connection
client.close()
'''

# Write the script content to a randomly named .py file
random_filename = generate_random_filename()
with open(random_filename, 'w') as file:
    file.write(script_content)

print(f"PyMongo insert script saved to: {random_filename}")