import cv2
import numpy as np
import os

# Load an image from file
# For this example, we'll create a simple synthetic image if a file isn't provided.
image = np.zeros((300, 300, 3), dtype=np.uint8)
image[:] = [255, 0, 0]  # Fill the image with blue color

# Draw a circle to make it more interesting
cv2.circle(image, (150, 150), 100, (0, 255, 0), -1)

# Print a message indicating the image would be displayed
print("Displaying the image is skipped in this environment, but it would appear in a window with title 'Generated Image'.")

# Save the image to a file
cv2.imwrite('generated_output_image.png', image)

print("Image displayed and saved as 'generated_output_image.png'.")