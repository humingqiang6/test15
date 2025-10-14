import requests
import random
import string

# Example REST API endpoint (JSONPlaceholder for testing)
api_url = "https://jsonplaceholder.typicode.com/posts/1"

# Make the GET request
response = requests.get(api_url)

# Check if the request was successful
if response.status_code == 200:
    data = response.json()
    print("Data fetched successfully:", data)

    # Generate a random filename
    random_filename = "api_data_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"

    # Save the data to the randomly named file
    with open(random_filename, 'w') as f:
        f.write(f"# Data fetched from {api_url}\n")
        f.write("api_response = ")
        f.write(repr(data))
        print(f"Data saved to {random_filename}")
else:
    print(f"Failed to fetch data. Status code: {response.status_code}")
