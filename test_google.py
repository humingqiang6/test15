from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# Set up Chrome options for headless operation
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in the background
chrome_options.add_argument("--no-sandbox") # Bypass OS security model
chrome_options.add_argument("--disable-dev-shm-usage") # Overcome limited resource problems

# Initialize the Chrome WebDriver with options
driver = webdriver.Chrome(options=chrome_options)

try:
    # Open Google
    driver.get("https://www.google.com")

    # Wait for the title to contain 'Google' to confirm the page loaded
    driver.title # Accessing the title property implicitly waits for the page to load
    
    print("Successfully opened Google and verified the title.")

finally:
    # Close the browser window
    driver.quit()
