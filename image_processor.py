import cv2
import numpy as np
import os
from datetime import datetime
import random
import string

def generate_random_filename():
    """Generate a random filename with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"image_script_{timestamp}_{random_string}.py"

def main():
    # Load an image (using a placeholder - you can change this path)
    # If no image exists, we'll create a simple colored image
    sample_image_path = "sample.jpg"
    
    # Create a sample image if one doesn't exist
    if not os.path.exists(sample_image_path):
        # Create a sample image with OpenCV
        sample_img = np.zeros((300, 300, 3), dtype=np.uint8)
        sample_img[:] = [255, 100, 50]  # Blue background
        cv2.rectangle(sample_img, (50, 50), (250, 250), (0, 255, 0), -1)  # Green square
        cv2.putText(sample_img, 'Sample', (100, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        cv2.imwrite(sample_image_path, sample_img)
        print(f"Created sample image: {sample_image_path}")
    
    # Load the image
    image = cv2.imread(sample_image_path)
    
    if image is None:
        print("Error: Could not load image.")
        return
    
    # Display the image
    cv2.imshow('Loaded Image', image)
    print("Displaying image. Press any key to continue...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Print image info
    height, width, channels = image.shape
    print(f"Image dimensions: {width}x{height}, Channels: {channels}")
    
    # Generate a random filename for the script
    random_script_name = generate_random_filename()
    
    # Write this script to the randomly named file
    script_content = '''import cv2
import numpy as np
import os
from datetime import datetime
import random
import string

def generate_random_filename():
    """Generate a random filename with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"image_script_{timestamp}_{random_string}.py"

def main():
    # Load an image (using a placeholder - you can change this path)
    # If no image exists, we'll create a simple colored image
    sample_image_path = "sample.jpg"
    
    # Create a sample image if one doesn't exist
    if not os.path.exists(sample_image_path):
        # Create a sample image with OpenCV
        sample_img = np.zeros((300, 300, 3), dtype=np.uint8)
        sample_img[:] = [255, 100, 50]  # Blue background
        cv2.rectangle(sample_img, (50, 50), (250, 250), (0, 255, 0), -1)  # Green square
        cv2.putText(sample_img, 'Sample', (100, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        cv2.imwrite(sample_image_path, sample_img)
        print(f"Created sample image: {sample_image_path}")
    
    # Load the image
    image = cv2.imread(sample_image_path)
    
    if image is None:
        print("Error: Could not load image.")
        return
    
    # Display the image
    cv2.imshow('Loaded Image', image)
    print("Displaying image. Press any key to continue...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Print image info
    height, width, channels = image.shape
    print(f"Image dimensions: {width}x{height}, Channels: {channels}")

if __name__ == "__main__":
    main()
'''
    
    with open(random_script_name, 'w') as f:
        f.write(script_content)
    
    print(f"Script saved to randomly named file: {random_script_name}")

if __name__ == "__main__":
    main()