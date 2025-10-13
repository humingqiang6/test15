import cv2
import numpy as np
import sys
import os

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
# This will likely fail in a headless environment, so we wrap it in a try block.
try:
    cv2.imshow('Loaded Image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
except cv2.error as e:
    print(f"Could not display image (this is expected in headless environments): {e}")

print("Image loading/display logic completed.")