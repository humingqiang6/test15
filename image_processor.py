import cv2
import numpy as np
import os

# Load an image from the current directory
image_path = 'sample_image.jpg' # Assuming an image exists, otherwise create a blank one
if os.path.exists(image_path):
    image = cv2.imread(image_path)
    print(f"Loaded image from {image_path}")
else:
    # Create a sample image if one doesn't exist
    print(f"Image {image_path} not found. Creating a sample image.")
    image = np.zeros((300, 300, 3), dtype=np.uint8)
    image[:] = [255, 0, 0] # Blue color
    cv2.rectangle(image, (100, 100), (200, 200), (0, 255, 0), -1) # Green rectangle
    cv2.putText(image, 'Sample', (110, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

# Display the image
cv2.imshow('Loaded Image', image)
cv2.waitKey(0) # Wait for a key press
cv2.destroyAllWindows() # Close the window

# Save the script with a random name
import random
import string

random_name = 'script_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'
with open(random_name, 'w') as f:
    f.write('# This script was generated randomly\\n')
    f.write('# It loads, displays, and defines an image operation script\\n\\n')
    f.write('import cv2\\n')
    f.write('import numpy as np\\n')
    f.write('import os\\n\\n')

    f.write('image_path = \\'sample_image.jpg\\'\\n')
    f.write('if os.path.exists(image_path):\\n')
    f.write('    image = cv2.imread(image_path)\\n')
    f.write('    print(f\\"Loaded image from {image_path}\\")\\n')
    f.write('else:\\n')
    f.write('    print(f\\"Image {image_path} not found. Creating a sample image.\\")\\n')
    f.write('    image = np.zeros((300, 300, 3), dtype=np.uint8)\\n')
    f.write('    image[:] = [255, 0, 0] # Blue color\\n')
    f.write('    cv2.rectangle(image, (100, 100), (200, 200), (0, 255, 0), -1) # Green rectangle\\n')
    f.write('    cv2.putText(image, \\'Sample\\', (110, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)\\n\\n')

    f.write('cv2.imshow(\\'Loaded Image\\', image)\\n')
    f.write('cv2.waitKey(0)\\n')
    f.write('cv2.destroyAllWindows()\\n\\n')

    f.write('print(\\"Image processing script completed.\\")\\n')

print(f"Script saved as {random_name}")
