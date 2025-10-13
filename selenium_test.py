from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from geckodriver_autoinstaller import install
import time
import random
import string

# Generate a random filename
random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'

# Initialize the Firefox driver using geckodriver-autoinstaller
service = Service(install())

# Set Firefox options for headless mode (important for environments without a GUI)
from selenium.webdriver.firefox.options import Options
firefox_options = Options()
firefox_options.add_argument("--headless") # Add this for headless mode

driver = webdriver.Firefox(service=service, options=firefox_options)

try:
    # Navigate to Google
    driver.get("https://www.google.com")

    # Wait a bit to ensure the page loads
    time.sleep(2)

    # Example of finding an element (the Google search box)
    search_box = driver.find_element(By.NAME, "q")
    print(f"Found search box on {driver.current_url}")

    # You can add more interactions here

finally:
    # Close the browser
    driver.quit()

print(f"Selenium script executed successfully. (Not saving to {random_filename} as the script itself is already in a file.)")
