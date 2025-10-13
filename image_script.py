import cv2
import numpy as np
import os

# Load an image from the workspace directory or use a placeholder
image_path = '/workspace/placeholder_image.jpg'  # This path might not exist, see comment below
# For demonstration, we'll create a simple synthetic image instead of loading a real one
# because loading a non-existent file would cause an error.
# img = cv2.imread(image_path)

# Create a blank image (a 300x300 blue square for example)
img = np.zeros((300, 300, 3), dtype=np.uint8)
img[:] = [255, 0, 0]  # Fill with blue color

if img is None:
    print("Error: Could not load image.")
else:
    # Save the image (the synthetic one created above) with a random name
    import random
    import string
    random_name = 'random_output_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6)) + '.jpg'
    success = cv2.imwrite(random_name, img)
    if success:
        print(f"Image saved successfully as {random_name}")
    else:
        print("Failed to save image.")
