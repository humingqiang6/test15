import pandas as pd
import random
import string
import os

def generate_random_filename(ext='.py'):
    """Generates a random filename with the specified extension."""
    name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{name}{ext}"

def create_and_filter_script():
    """Creates the filtering script and saves it with a random name."""
    # Sample DataFrame creation and filtering logic
    df_content = """
import pandas as pd

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 30, 22],
    'City': ['New York', 'London', 'Paris', 'New York', 'Tokyo']
}
df = pd.DataFrame(data)

# Filter the DataFrame (e.g., Age > 25)
filtered_df = df[df['Age'] > 25]

# Save the filtered DataFrame to a new CSV file
filtered_df.to_csv('filtered_output.csv', index=False)

print("DataFrame filtered and saved to 'filtered_output.csv'.")
print(filtered_df)
"""

    # Generate a random filename
    random_filename = generate_random_filename()

    # Write the script content to the file
    with open(random_filename, 'w') as f:
        f.write(df_content)

    print(f"Script created and saved as {random_filename}")
    return random_filename

if __name__ == "__main__":
    filename = create_and_filter_script()
    print(f"Generated file: {filename}")