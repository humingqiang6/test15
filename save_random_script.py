import random
import string

# Read the content of the core OpenCV script
with open('/workspace/core_opencv_script.py', 'r') as f:
    script_content = f.read()

# Generate a random filename
random_name = "opencv_script_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6)) + ".py"

# Write the content to the new file
with open(random_name, 'w') as f:
    f.write(script_content)

print(f"Core script saved to a new file: {random_name}")