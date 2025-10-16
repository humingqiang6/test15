# Ruby script to iterate through an array using a block and print elements

# Define an example array
array = [1, 2, 3, 4, 5, 'hello', 'world', 10.5]

# Using each block to iterate through the array and print each element
puts "Iterating through array using a block:"
array.each do |element|
  puts element
end

puts "\nUsing a different block syntax:"
# Alternative block syntax using {}
[10, 20, 30].each { |num| puts "Number: #{num}" }