import cv2
import numpy as np

# Create a simple placeholder image
img = np.zeros((300, 300, 3), dtype=np.uint8)
# Add some color blocks to make it visible
img[50:150, 50:150] = [255, 0, 0]  # Blue square
img[150:250, 150:250] = [0, 255, 0]  # Green square
img[50:150, 150:250] = [0, 0, 255]  # Red square
img[150:250, 50:150] = [255, 255, 0]  # Cyan square

# Save the placeholder image
cv2.imwrite('placeholder_image.jpg', img)
print("Placeholder image created: placeholder_image.jpg")