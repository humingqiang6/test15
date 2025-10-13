import cv2
import numpy as np
import os

# Load an image from file
# For demonstration, we'll create a simple synthetic image if a file is not found.
image_path = 'example_image.jpg'  # Replace with your image path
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
    # Create a simple synthetic image (a gradient)
    height, width = 300, 300
    image = np.zeros((height, width, 3), dtype=np.uint8)
    for i in range(height):
        for j in range(width):
            image[i, j] = [i % 256, j % 256, (i + j) % 256]

# Display the image in a window
cv2.imshow('Loaded Image', image)
cv2.waitKey(0)  # Wait for a key press
cv2.destroyAllWindows()  # Close the window

# Save the script itself to a randomly named .py file
import random
import string

random_name = "script_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"
with open(random_name, 'w') as f:
    f.write('# This script was saved with a random name\n')
    f.write('# It loads, displays, and saves an image\n\n')
    f.write('# ... (previous code here, this is the generated script) ...\n')
    f.write('import cv2\n')
    f.write('import numpy as np\n')
    f.write('import os\n')
    f.write('import random\n')
    f.write('import string\n\n')
    f.write('# Load an image from file\n')
    f.write('image_path = \'example_image.jpg\'\n')
    f.write('if os.path.exists(image_path):\n')
    f.write('    image = cv2.imread(image_path)\n')
    f.write('    if image is None:\n')
    f.write('        print(f"Could not load image from {image_path}. Creating a synthetic one.")\n')
    f.write('        create_synthetic = True\n')
    f.write('    else:\n')
    f.write('        create_synthetic = False\n')
    f.write('else:\n')
    f.write('    print(f"Image file {image_path} not found. Creating a synthetic one.")\n')
    f.write('    create_synthetic = True\n\n')
    f.write('if create_synthetic:\n')
    f.write('    height, width = 300, 300\n')
    f.write('    image = np.zeros((height, width, 3), dtype=np.uint8)\n')
    f.write('    for i in range(height):\n')
    f.write('        for j in range(width):\n')
    f.write('            image[i, j] = [i % 256, j % 256, (i + j) % 256]\n\n')
    f.write('# Display the image in a window\n')
    f.write('cv2.imshow(\'Loaded Image\', image)\n')
    f.write('cv2.waitKey(0)\n')
    f.write('cv2.destroyAllWindows()\n\n')
    f.write('# Generate random name and save script\n')
    f.write('random_name = "script_" + \'\'.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"\n')
    f.write('print(f"Script saved as {random_name}")\n')

print(f"Script saved as {random_name}")
