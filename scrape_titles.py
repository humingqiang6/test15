#!/usr/bin/env python3
"""
A simple web scraper to extract and print the title of a given webpage.
"""

import requests
from bs4 import BeautifulSoup

def scrape_page_title(url):
    """
    Scrapes the title from the given URL.

    Args:
        url (str): The URL of the webpage to scrape.

    Returns:
        str: The title of the webpage, or None if not found or an error occurs.
    """
    try:
        # Send a GET request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # Create a BeautifulSoup object to parse the HTML content
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find the title tag
        title_tag = soup.find('title')

        if title_tag:
            # Return the text content of the title tag
            return title_tag.get_text(strip=True)
        else:
            # Return None if no title tag is found
            return None

    except requests.exceptions.RequestException as e:
        # Handle any errors during the request (e.g., network issues, invalid URL)
        print(f"An error occurred while fetching the page: {e}")
        return None
    except Exception as e:
        # Handle any other unexpected errors
        print(f"An unexpected error occurred: {e}")
        return None

if __name__ == "__main__":
    # Example URL - replace this with the target URL you want to scrape
    url = "https://httpbin.org/html"  # A test page that usually has a title

    title = scrape_page_title(url)

    if title:
        print(f"The title of the page '{url}' is: {title}")
    else:
        print(f"Could not find the title of the page '{url}'.")
