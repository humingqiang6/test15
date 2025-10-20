# Julia script for basic array operations

using Statistics

# Define an example array
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

println("Original array: ", arr)

# Calculate the sum of the array
sum_result = sum(arr)
println("Sum of array elements: ", sum_result)

# Calculate the mean of the array
mean_result = mean(arr)
println("Mean of array elements: ", mean_result)

# Additional array operations
println("Length of array: ", length(arr))
println("Maximum value: ", maximum(arr))
println("Minimum value: ", minimum(arr))
println("Sorted array: ", sort(arr))

# Create another array for demonstration
arr2 = [2.5, 4.7, 1.3, 8.9, 5.1]

println("\nSecond array: ", arr2)
println("Sum of second array: ", sum(arr2))
println("Mean of second array: ", mean(arr2))

# Using anonymous function to transform array
squared_arr = map(x -> x^2, arr)
println("Squared array: ", squared_arr)

# Calculate sum and mean using built-in functions
println("Sum using built-in function: ", sum(squared_arr))
println("Mean using built-in function: ", mean(squared_arr))