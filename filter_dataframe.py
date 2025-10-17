import pandas as pd
import random
import string
import os

def generate_random_filename(extension='.py'):
    """Generate a random filename with the specified extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return random_name + extension

def filter_and_save_dataframe():
    # Create a sample DataFrame
    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
        'Age': [25, 30, 35, 28, 22, 33],
        'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Berlin'],
        'Salary': [50000, 60000, 70000, 55000, 45000, 65000]
    }
    
    df = pd.DataFrame(data)
    print("Original DataFrame:")
    print(df)
    print()
    
    # Filter the DataFrame: People older than 25
    filtered_df = df[df['Age'] > 25]
    print("Filtered DataFrame (Age > 25):")
    print(filtered_df)
    print()
    
    # Generate a random filename
    random_filename = generate_random_filename('.py')
    print(f"Saving filtered DataFrame to: {random_filename}")
    
    # Create content for the new .py file
    file_content = f"""# This file was generated with a filtered DataFrame
import pandas as pd

# Filtered DataFrame (Age > 25)
data = {filtered_df.to_dict('records')}

# Convert back to DataFrame
filtered_df = pd.DataFrame(data)

print("Filtered DataFrame loaded from {random_filename}:")
print(filtered_df)
"""
    
    # Write the content to the randomly named .py file
    with open(random_filename, 'w') as f:
        f.write(file_content)
    
    print(f"Successfully created {random_filename} with the filtered DataFrame")
    
    # Verify the file was created
    if os.path.exists(random_filename):
        print(f"File {random_filename} exists and was created successfully!")
    else:
        print(f"Error: File {random_filename} was not created!")

if __name__ == "__main__":
    filter_and_save_dataframe()