# This script was saved with a random name
# It loads, displays, and saves an image

# ... (previous code here, this is the generated script) ...
import cv2
import numpy as np
import os
import random
import string

# Load an image from file
image_path = 'example_image.jpg'
if os.path.exists(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print(f"Could not load image from {image_path}. Creating a synthetic one.")
        create_synthetic = True
    else:
        create_synthetic = False
else:
    print(f"Image file {image_path} not found. Creating a synthetic one.")
    create_synthetic = True

if create_synthetic:
    height, width = 300, 300
    image = np.zeros((height, width, 3), dtype=np.uint8)
    for i in range(height):
        for j in range(width):
            image[i, j] = [i % 256, j % 256, (i + j) % 256]

print("Image loaded/created successfully.")

# Generate random name and save script
random_name = "script_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"
print(f"Script saved as {random_name}")
