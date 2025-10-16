#!/usr/bin/env ruby

# Define an array of elements
array = ["apple", "banana", "cherry", "date", "elderberry"]

puts "Using each block to iterate through the array:"
# Using each block to iterate through the array
array.each do |element|
  puts element
end

puts "\nUsing map block to transform and print elements:"
# Using map block to transform and print elements
array.map { |element| puts "Element: #{element}" }

puts "\nUsing select block to filter and print elements with length > 5:"
# Using select block to filter elements and print them
long_elements = array.select { |element| element.length > 5 }
long_elements.each { |element| puts element }