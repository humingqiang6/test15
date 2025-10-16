import os
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def create_random_script():
    """Read the template and save it to a randomly named .py file"""
    # Read the template file
    with open('/workspace/api_script_template.py', 'r') as template_file:
        template_content = template_file.read()
    
    # Generate a random filename
    random_filename = generate_random_filename()
    random_filepath = f"/workspace/{random_filename}"
    
    # Write the content to the new random file
    with open(random_filepath, 'w') as random_file:
        random_file.write(template_content)
    
    print(f"Created script: {random_filepath}")
    return random_filepath

if __name__ == "__main__":
    create_random_script()