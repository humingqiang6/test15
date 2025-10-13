#!/usr/bin/env python3
"""
A simple web scraper to extract and print the title of a given webpage.
"""

import requests
from bs4 import BeautifulSoup


def scrape_page_title(url):
    """
    Fetches a webpage and prints its title.

    Args:
        url (str): The URL of the webpage to scrape.

    Returns:
        str: The title of the page, or an error message.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        soup = BeautifulSoup(response.text, 'html.parser')
        title_tag = soup.find('title')

        if title_tag:
            return title_tag.get_text(strip=True)
        else:
            return "Title tag not found"

    except requests.exceptions.RequestException as e:
        return f"An error occurred while fetching the page: {e}"

    except Exception as e:
        return f"An unexpected error occurred: {e}"


if __name__ == "__main__":
    # Example URL - replace this with the target URL you want to scrape
    url_to_scrape = "https://httpbin.org/html"  # A test page that usually has a title

    title = scrape_page_title(url_to_scrape)
    print(f"The title of the page '{url_to_scrape}' is:\n{title}")