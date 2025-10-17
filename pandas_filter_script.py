import pandas as pd
import random
import string
import os

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry'],
    'Age': [25, 30, 35, 28, 22, 40, 33, 27],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Berlin', 'Madrid', 'Rome'],
    'Salary': [50000, 60000, 70000, 55000, 45000, 80000, 65000, 58000]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print("\n" + "="*50 + "\n")

# Filter the DataFrame: select people older than 28 and with salary > 55000
filtered_df = df[(df['Age'] > 28) & (df['Salary'] > 55000)]

print("Filtered DataFrame (Age > 28 and Salary > 55000):")
print(filtered_df)
print("\n" + "="*50 + "\n")

# Generate a random filename for the Python file
def generate_random_filename():
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

# Save the filtered DataFrame to a randomly named Python file
random_filename = generate_random_filename()

with open(random_filename, 'w') as file:
    file.write("# Filtered DataFrame saved to Python file\n\n")
    file.write("import pandas as pd\n\n")
    file.write("# Data from filtered DataFrame\n")
    file.write(f"filtered_data = {filtered_df.to_dict('records')}\n\n")
    file.write("# Convert to DataFrame\n")
    file.write("df_filtered = pd.DataFrame(filtered_data)\n\n")
    file.write("print('Filtered DataFrame:')\n")
    file.write("print(df_filtered)\n")

print(f"Filtered DataFrame saved to: {random_filename}")
print(f"File contents:")
print("="*50)
with open(random_filename, 'r') as file:
    print(file.read())