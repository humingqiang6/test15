import requests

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
