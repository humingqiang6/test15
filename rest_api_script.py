#!/usr/bin/env python3
"""
A Python script that uses the Requests library to call a REST API.
This script will fetch data from a public API and display the results.
"""

import requests
import json
import random
import string

def call_rest_api():
    """
    Function to call a REST API and return the response
    """
    # Using JSONPlaceholder API which is a free testing API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    try:
        # Make a GET request to the API
        response = requests.get(api_url)
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Return the JSON response
        return response.json()
        
    except requests.exceptions.RequestException as e:
        print(f"Error occurred while calling the API: {e}")
        return None

def generate_random_filename():
    """
    Generate a random filename with .py extension
    """
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def main():
    print("Calling REST API...")
    data = call_rest_api()
    
    if data:
        print("API call successful!")
        print("Data received:")
        print(json.dumps(data, indent=2))
        
        # Generate a random filename
        random_filename = generate_random_filename()
        print(f"\nSaving this script to a randomly named file: {random_filename}")
        
        # Read the current script content
        with open(__file__, 'r') as source_file:
            script_content = source_file.read()
        
        # Write the script content to the randomly named file
        with open(random_filename, 'w') as target_file:
            target_file.write(script_content)
        
        print(f"Script successfully saved as {random_filename}")
    else:
        print("Failed to get data from the API")

if __name__ == "__main__":
    main()