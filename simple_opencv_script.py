import cv2
import numpy as np
import random
import string
import os

def create_and_save_image():
    """
    Create an image, save it, and save the script to a randomly named .py file
    """
    # Create a sample image (a simple colored rectangle with text)
    image = np.zeros((300, 300, 3), dtype=np.uint8)
    image[:] = [255, 100, 50]  # Blue, Green, Red values (orange color)
    
    # Draw a rectangle
    cv2.rectangle(image, (50, 50), (250, 250), (0, 255, 0), 2)
    
    # Add some text
    cv2.putText(image, 'Sample', (110, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Try to display the image (handle headless environments)
    try:
        cv2.imshow('Created Image', image)
        print("Press any key to continue...")
        cv2.waitKey(0)  # Wait for a key press
        cv2.destroyAllWindows()  # Close the window
        print("Image displayed successfully")
    except:
        print("Could not display image (likely running in headless environment)")
        print("Continuing without display...")
    
    # Save the image to a file first
    image_filename = 'created_image.jpg'
    cv2.imwrite(image_filename, image)
    print(f"Image saved as: {image_filename}")
    
    # Generate a random filename with .py extension
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'
    
    # Create a new script file with random name that will recreate this image
    with open(random_name, 'w') as f:
        f.write("# This script was generated with random name to recreate an image\n")
        f.write("import cv2\n")
        f.write("import numpy as np\n")
        f.write("import random\n")
        f.write("import string\n\n")
        
        f.write("# Recreate the same image\n")
        f.write(f"image = np.zeros({list(image.shape)}, dtype=np.uint8)\n")
        f.write(f"image[:] = [255, 100, 50]\n")
        f.write(f"cv2.rectangle(image, (50, 50), (250, 250), (0, 255, 0), 2)\n")
        f.write(f"cv2.putText(image, 'Sample', (110, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)\n\n")
        
        f.write("# Try to display the image\n")
        f.write("try:\n")
        f.write("    cv2.imshow('Recreated Image', image)\n")
        f.write("    cv2.waitKey(0)\n")
        f.write("    cv2.destroyAllWindows()\n")
        f.write("    print('Recreated image displayed successfully')\n")
        f.write("except:\n")
        f.write("    print('Could not display recreated image')\n\n")
        
        f.write("# Save the recreated image\n")
        f.write("cv2.imwrite('recreated_image.jpg', image)\n")
        f.write("print('Recreated image saved as recreated_image.jpg')\n")
    
    print(f"Script saved to: {random_name}")
    return random_name

# Example usage
if __name__ == "__main__":
    print("Creating and processing image...")
    create_and_save_image()