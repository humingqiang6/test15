# Ruby script to demonstrate using blocks to iterate through an array and print elements

# Define an example array
array = [1, 2, 3, 4, 5, 'hello', 'world', 10.5]

# Method 1: Using .each block to iterate and print elements
puts "Using .each block:"
array.each do |element|
  puts element
end

puts "\nUsing .each with a block in one line:"
array.each { |element| puts element }

# Method 2: Using .each_with_index to print elements with their index
puts "\nUsing .each_with_index block:"
array.each_with_index do |element, index|
  puts "Index #{index}: #{element}"
end

# Method 3: Using a custom block method
puts "\nUsing a custom block method:"
def iterate_array(arr)
  arr.each { |element| yield(element) if block_given? }
end

iterate_array(array) { |item| puts "Custom iteration: #{item}" }