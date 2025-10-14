// Function to filter even numbers from an array
function filterEvenNumbers(arr) {
  return arr.filter(num => num % 2 === 0);
}

// Export the function for potential reuse
module.exports = { filterEvenNumbers };

// Example usage and file writing logic
const fs = require('fs');

// Sample input array
const inputArray = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// Filter the even numbers
const evenNumbers = filterEvenNumbers(inputArray);

// Generate a random filename
const randomFileName = `filtered_evens_${Math.floor(Math.random() * 10000)}.txt`;

// Write the result to the random file
fs.writeFileSync(randomFileName, JSON.stringify(evenNumbers), 'utf8');

console.log(`Filtered even numbers: ${JSON.stringify(evenNumbers)}`);
console.log(`Saved to file: ${randomFileName}`);