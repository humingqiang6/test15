import cv2
import numpy as np
import os
import sys

# Load an image from the system (using a common default image for testing)
# If you have a specific image path, replace this string.
image_path = '/workspace/lena.png' # Example path, might not exist

# Check if a specific image path was provided as a command line argument
if len(sys.argv) > 1:
    image_path = sys.argv[1]

# Try to load the image
image = cv2.imread(image_path)

# Check if the image was loaded successfully
if image is None:
    print(f"Error: Could not load image from {image_path}. Using a blank image instead.")
    # Create a blank black image as a fallback
    image = np.zeros((400, 600, 3), dtype=np.uint8)
    cv2.putText(image, 'Image not found!', (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)

# Display the image in a window
cv2.imshow('Loaded Image', image)

# Wait for a key press indefinitely
cv2.waitKey(0)

# Destroy all OpenCV windows
cv2.destroyAllWindows()

# Save the script to a randomly named .py file
import random
import string

random_name = "opencv_script_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6)) + ".py"
with open(random_name, 'w') as f:
    f.write('''import cv2
import numpy as np
import os
import sys

# Load an image from the system (using a common default image for testing)
# If you have a specific image path, replace this string.
image_path = '/workspace/lena.png' # Example path, might not exist

# Check if a specific image path was provided as a command line argument
if len(sys.argv) > 1:
    image_path = sys.argv[1]

# Try to load the image
image = cv2.imread(image_path)

# Check if the image was loaded successfully
if image is None:
    print(f"Error: Could not load image from {image_path}. Using a blank image instead.")
    # Create a blank black image as a fallback
    image = np.zeros((400, 600, 3), dtype=np.uint8)
    cv2.putText(image, 'Image not found!', (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)

# Display the image in a window
cv2.imshow('Loaded Image', image)

# Wait for a key press indefinitely
cv2.waitKey(0)

# Destroy all OpenCV windows
cv2.destroyAllWindows()
''')

print(f"Script saved as {random_name}")
