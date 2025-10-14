from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_open_google():
    from selenium.webdriver.chrome.options import Options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    try:
        driver.get("https://www.google.com")
        print("Page title is:", driver.title)
        time.sleep(2)  # Simulate some action time
    finally:
        driver.quit()

if __name__ == "__main__":
    test_open_google()
