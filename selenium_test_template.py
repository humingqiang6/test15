from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def test_open_google():
    # Initialize the driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    try:
        # Open Google
        driver.get("https://www.google.com")
        # Pause to see the page (optional)
        time.sleep(2)
        print("Successfully opened Google.")
        # You can add more interactions here
    finally:
        # Close the driver
        driver.quit()

if __name__ == "__main__":
    test_open_google()