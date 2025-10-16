# Load a CSV file and print summary statistics

# Load the CSV file (assuming it's named 'data.csv', but you can change this)
# Replace 'data.csv' with the path to your actual CSV file
csv_file <- "data.csv"
data <- read.csv(csv_file)

# Print basic information about the dataset
cat("Dataset dimensions:", dim(data), "\n")
cat("Column names:", names(data), "\n\n")

# Print summary statistics
cat("Summary statistics:\n")
print(summary(data))

# Print the first few rows
cat("\nFirst 6 rows:\n")
print(head(data))

# Print data types of each column
cat("\nData types:\n")
print(sapply(data, class))