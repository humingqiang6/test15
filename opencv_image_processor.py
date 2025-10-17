import cv2
import numpy as np
import random
import string
import os

def load_display_and_save_image(image_path=None):
    """
    Load an image, display it, and save the image data to a randomly named .py file
    """
    # If no image path is provided, create a sample image
    if image_path is None or not os.path.exists(image_path):
        print("No image provided or found. Creating a sample image.")
        # Create a sample image (a simple colored rectangle with text)
        image = np.zeros((300, 300, 3), dtype=np.uint8)
        image[:] = [255, 100, 50]  # Blue, Green, Red values (orange color)
        
        # Draw a rectangle
        cv2.rectangle(image, (50, 50), (250, 250), (0, 255, 0), 2)
        
        # Add some text
        cv2.putText(image, 'Sample', (110, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    else:
        # Load the image from the provided path
        image = cv2.imread(image_path)
        if image is None:
            print(f"Error: Could not load image from {image_path}")
            return

    # Display the image (only if running in an environment with GUI support)
    try:
        cv2.imshow('Loaded Image', image)
        cv2.waitKey(0)  # Wait for a key press
        cv2.destroyAllWindows()  # Close the window
        print("Image displayed successfully")
    except cv2.error as e:
        print(f"Could not display image (likely running in headless environment): {e}")
        print("Continuing without display...")
    
    # Generate a random filename with .py extension
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'
    
    # Save the image as a numpy array to the randomly named .py file
    with open(random_name, 'w') as f:
        f.write("# This file contains image data saved as a numpy array\n")
        f.write("import numpy as np\n\n")
        f.write(f"# Image shape: {image.shape}\n")
        f.write("image_data = ")
        # Write the numpy array representation of the image
        f.write(repr(image.tolist()))
        f.write("\n\n# To use this image data:\n")
        f.write("# loaded_image = np.array(image_data, dtype=np.uint8)\n")
    
    print(f"Image data saved to: {random_name}")
    return random_name

# Example usage
if __name__ == "__main__":
    # Call the function without an image path to create a sample
    load_display_and_save_image()