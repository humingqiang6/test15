import pymongo
import random
import string

def generate_random_filename():
    """Generate a random Python filename"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def insert_document():
    """Connect to MongoDB and insert a sample document"""
    try:
        # Connect to MongoDB (assuming default localhost:27017)
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        
        # Create or access database
        db = client["sample_db"]
        
        # Create or access collection
        collection = db["sample_collection"]
        
        # Sample document to insert
        sample_document = {
            "name": "John Doe",
            "age": 30,
            "email": "john.doe@example.com",
            "random_id": ''.join(random.choices(string.ascii_letters + string.digits, k=8))
        }
        
        # Insert the document
        result = collection.insert_one(sample_document)
        
        print(f"Document inserted with ID: {result.inserted_id}")
        
        # Close the connection
        client.close()
        
        return True
        
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

def save_to_random_file():
    """Save this script to a randomly named Python file"""
    # Get the content of the current script
    with open(__file__, 'r') as f:
        script_content = f.read()
    
    # Generate a random filename
    random_filename = generate_random_filename()
    
    # Write the script content to the new file
    with open(random_filename, 'w') as f:
        f.write(script_content)
    
    print(f"Script saved to randomly named file: {random_filename}")
    return random_filename

if __name__ == "__main__":
    success = insert_document()
    if success:
        print("Document insertion completed successfully!")
    else:
        print("Document insertion failed!")
    
    # Save this script to a randomly named file
    random_file = save_to_random_file()
    print(f"Created new file with random name: {random_file}")