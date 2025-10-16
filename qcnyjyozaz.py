import cv2
import numpy as np
import random
import string
import os

def generate_random_filename():
    """Generate a random filename with .jpg extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(10))
    return f"{random_name}.jpg"

# Load an image from file
image_path = 'placeholder_image.jpg'
image = cv2.imread(image_path)

# Check if image is loaded successfully
if image is None:
    print(f"Error: Could not load image from {image_path}")
else:
    print(f"Image loaded successfully with shape: {image.shape}")
    
    # In a headless environment, we'll skip the display and just save the image
    print("Running in headless environment, skipping display...")
    
    # Generate a random filename and save the image
    random_filename = generate_random_filename()
    cv2.imwrite(random_filename, image)
    print(f"Image saved with random filename: {random_filename}")
    
    # Also list the saved files in the directory
    print("\nFiles in current directory:")
    for file in os.listdir('.'):
        if file.endswith(('.jpg', '.png', '.jpeg', '.bmp', '.tiff')):
            print(f"  - {file}")
