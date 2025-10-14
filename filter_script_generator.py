import pandas as pd
import random
import string
import os

def generate_random_filename(extension=".py"):
    """Generates a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_name}{extension}"

def create_filter_script():
    """Creates the content for the filter script."""
    script_content = '''import pandas as pd

# Sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 28, 22],
    'City': ['New York', 'London', 'Paris', 'Sydney', 'Tokyo']
}
df = pd.DataFrame(data)

# Filter the DataFrame (example: Age > 25)
filtered_df = df[df['Age'] > 25]

print("Filtered DataFrame:")
print(filtered_df)

# Save the filtered DataFrame to a new CSV file
filtered_df.to_csv('filtered_data.csv', index=False)
print("\\nFiltered DataFrame saved to 'filtered_data.csv'.")
'''
    return script_content

def main():
    # Generate a random filename
    random_filename = generate_random_filename()

    # Get the script content
    script_content = create_filter_script()

    # Write the script content to the randomly named file
    with open(random_filename, 'w') as f:
        f.write(script_content)

    print(f"Python script created: {random_filename}")

    # Execute the generated script to demonstrate its functionality
    print(f"\\nExecuting the generated script ({random_filename}):")
    exec_globals = {}
    exec(open(random_filename).read(), exec_globals)

    # Clean up the generated CSV file if it exists
    if os.path.exists('filtered_data.csv'):
        os.remove('filtered_data.csv')
        print("\\nCleaned up 'filtered_data.csv'.")

    # Optionally, clean up the generated .py script as well
    # os.remove(random_filename)

if __name__ == "__main__":
    main()