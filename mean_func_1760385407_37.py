def calculate_mean(numbers):
  """
  Calculates the mean (average) of a list of numbers.

  Args:
    numbers: A list of numerical values.

  Returns:
    The mean of the numbers in the list.
  """
  if not numbers:
    raise ValueError("Cannot calculate mean of an empty list.")
  total = sum(numbers)
  count = len(numbers)
  return total / count

# Example usage (optional)
if __name__ == "__main__":
    sample_data = [10, 20, 30, 40, 50]
    mean_value = calculate_mean(sample_data)
    print(f"The mean of {sample_data} is: {mean_value}")