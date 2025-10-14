#!/usr/bin/env python3
"""
This script demonstrates how to call a REST API using the Requests library
and save the response data to a file.
"""

import requests
import json
import random
import string


def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_string}{extension}"


def call_api_and_save(url, output_filename):
    """
    Calls the specified API and saves the response to a file.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # Attempt to parse the response as JSON for pretty printing
        try:
            data = response.json()
            content_to_write = json.dumps(data, indent=2)
        except json.JSONDecodeError:
            # If the response is not JSON, save the raw text
            content_to_write = response.text

        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(content_to_write)

        print(f"API response saved to {output_filename}")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while calling the API: {e}")
    except IOError as e:
        print(f"An error occurred while writing the file: {e}")


if __name__ == "__main__":
    # Example API call to a public test API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"

    # Generate a random filename
    random_filename = generate_random_filename()

    # Call the API and save the response
    call_api_and_save(api_url, random_filename)
