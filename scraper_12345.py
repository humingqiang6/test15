import requests
from bs4 import BeautifulSoup

def scrape_page_titles(urls):
  """
  Scrapes the <title> tag from a list of URLs.

  Args:
    urls: A list of strings, where each string is a URL.

  Returns:
    A list of tuples, where each tuple contains the URL and its title.
  """
  results = []
  headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
  for url in urls:
    try:
      response = requests.get(url, headers=headers)
      response.raise_for_status() # Raises an HTTPError for bad responses
      soup = BeautifulSoup(response.text, 'html.parser')
      title_tag = soup.find('title')
      title = title_tag.string.strip() if title_tag else "No Title Found"
      results.append((url, title))
    except requests.exceptions.RequestException as e:
      print(f"Error fetching {url}: {e}")
      results.append((url, f"Error: {e}"))
  return results

if __name__ == "__main__":
  # Example usage
  urls_to_scrape = [
    "https://httpbin.org/html", # This site has a simple HTML page with a title
    "https://example.com"
  ]
  scraped_data = scrape_page_titles(urls_to_scrape)

  for url, title in scraped_data:
    print(f"URL: {url}")
    print(f"Title: {title}\n")
