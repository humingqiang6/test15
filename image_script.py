import cv2
import numpy as np
import os

# Load an image from file.
# For this example, we'll create a simple synthetic image if one doesn't exist.
image_path = 'example_image.jpg'

# Check if the example image exists, if not, create one using numpy
if not os.path.exists(image_path):
    print(f"Image {image_path} not found. Creating a simple synthetic image...")
    # Create a simple 3-channel image (BGR format for OpenCV)
    synthetic_image = np.zeros((300, 300, 3), dtype=np.uint8)
    # Draw a simple shape, e.g., a white rectangle in the center
    cv2.rectangle(synthetic_image, (100, 100), (200, 200), (255, 255, 255), -1)
    # Draw a colored triangle
    points = np.array([[150, 50], [50, 250], [250, 250]], np.int32)
    cv2.fillPoly(synthetic_image, [points], (0, 255, 0)) # Green triangle
    image = synthetic_image
    # Optionally, save the synthetic image to disk so it can be loaded again
    cv2.imwrite(image_path, synthetic_image)
    print(f"Synthetic image saved as {image_path}")
else:
    # Load the image from the specified path
    image = cv2.imread(image_path)

# Check if the image was loaded successfully
if image is None:
    print("Error: Could not load image.")
else:
    # Save the loaded (or created) image to a new file with a random name
    import random
    import string
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.jpg'
    cv2.imwrite(random_name, image)
    print(f"Image saved with random name: {random_name}")
