import cv2
import numpy as np
import os

# Load an image from the current directory. Replace 'input_image.jpg' with your image filename.
# For this example, we'll assume there's an image named 'lena.jpg' in the workspace.
image_path = 'lena.jpg'  # Change this to your image file
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image from {image_path}. Please check the filename.")
    # Create a dummy image if the file is not found
    image = np.zeros((300, 300, 3), dtype=np.uint8)
    cv2.putText(image, 'Image Not Found', (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

# Display the image in a window
cv2.imshow('Loaded Image', image)

# Wait for a key press and close the window
print("Press any key on the image window to close it and save the script.")
cv2.waitKey(0)
cv2.destroyAllWindows()

# This script itself is saved as 'image_script.py'
print("Script executed successfully.")