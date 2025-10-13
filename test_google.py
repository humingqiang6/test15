import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import random
import string

class TestGoogle(unittest.TestCase):

    def setUp(self):
        # Initialize the Chrome WebDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_open_google(self):
        """Test that opens Google homepage."""
        driver = self.driver
        driver.get("https://www.google.com")
        # Assert that 'Google' is in the page title
        self.assertIn("Google", driver.title)

    def tearDown(self):
        # Close the browser after the test
        self.driver.quit()

if __name__ == "__main__":
    # Generate a random filename
    random_filename = "test_google_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"
    print(f"Saving test to {random_filename}")
    # Write the current script content to the randomly named file
    with open(random_filename, 'w') as f:
        f.write(open(__file__).read())
    # Run the test using unittest
    unittest.main()