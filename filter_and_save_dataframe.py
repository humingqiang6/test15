import pandas as pd
import random
import string
import os

def filter_and_save_dataframe():
    # Create a sample DataFrame
    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace'],
        'Age': [25, 30, 35, 28, 22, 40, 26],
        'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Berlin', 'Rome'],
        'Salary': [50000, 60000, 70000, 55000, 45000, 80000, 52000]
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
    random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=12)) + '.py'

    # Save the filtered DataFrame to a Python file
    with open(random_filename, 'w') as f:
        f.write("# Filtered DataFrame saved to this file\n")
        f.write("import pandas as pd\n\n")
        f.write(f"filtered_data = {filtered_df.to_dict()}\n")
        f.write(f"df = pd.DataFrame(filtered_data)\n")
        f.write("\n# Display the saved DataFrame\n")
        f.write("print('Filtered DataFrame loaded from file:')\n")
        f.write("print(df)\n")
        f.write("# End of file\n")

    print(f"Filtered DataFrame saved to: {random_filename}")
    return random_filename

if __name__ == "__main__":
    filter_and_save_dataframe()