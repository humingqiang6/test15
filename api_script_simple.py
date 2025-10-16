import requests
import random
import string
import os

def call_rest_api():
    """
    Function to call a REST API and display the response
    """
    # Using JSONPlaceholder as a demo API
    url = "https://jsonplaceholder.typicode.com/posts/1"
    
    try:
        # Make a GET request to the API
        response = requests.get(url)
        
        # Check if the request was successful
        if response.status_code == 200:
            print("API call successful!")
            print("Response data:")
            print(response.json())
            return response.json()
        else:
            print(f"API call failed with status code: {response.status_code}")
            return None
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def generate_random_filename():
    """
    Generate a random filename with .py extension
    """
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def save_basic_script_to_random_file():
    """
    Save a basic API calling script to a randomly named .py file
    """
    # Define the content of a basic script that calls an API
    basic_script_content = '''import requests

def call_api():
    """
    Function to call a REST API
    """
    url = "https://jsonplaceholder.typicode.com/posts/1"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            print("API call successful!")
            print("Response data:")
            print(response.json())
        else:
            print(f"API call failed with status code: {response.status_code}")
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    call_api()
'''
    
    # Generate random filename
    random_filename = generate_random_filename()
    
    # Write the basic script content to the randomly named file
    with open(random_filename, 'w') as f:
        f.write(basic_script_content)
    
    print(f"Basic API script saved to {random_filename}")
    return random_filename

if __name__ == "__main__":
    # First call the API
    api_response = call_rest_api()
    
    # Then save a basic script to a random file
    random_file = save_basic_script_to_random_file()
    
    print(f"\\nAPI was called successfully and a new script was saved as: {random_file}")