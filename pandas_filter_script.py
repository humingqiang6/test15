import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 28, 22],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney'],
    'Salary': [50000, 60000, 70000, 55000, 45000]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

# Filter the DataFrame (e.g., people older than 27)
filtered_df = df[df['Age'] > 27]

print("Filtered DataFrame (Age > 27):")
print(filtered_df)
print()

# Generate a random filename
random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'

# Save the filtered DataFrame to a Python file
with open(random_filename, 'w') as f:
    f.write("# Filtered DataFrame saved to this file\n")
    f.write("import pandas as pd\n\n")
    f.write(f"filtered_data = {filtered_df.to_dict()}\n")
    f.write(f"df = pd.DataFrame(filtered_data)\n")
    f.write("# End of file\n")

print(f"Filtered DataFrame saved to: {random_filename}")