// Function to filter even numbers from an array and save to a randomly named file
const fs = require('fs');
const path = require('path');

/**
 * Filters even numbers from an array and saves them to a randomly named file
 * @param {number[]} array - Input array of numbers
 * @param {string} [directory='./'] - Directory to save the file (default is current directory)
 * @returns {string} - Path of the file where even numbers were saved
 */
function filterAndSaveEvenNumbers(array, directory = './') {
  // Filter even numbers from the array
  const evenNumbers = array.filter(num => num % 2 === 0);
  
  // Generate a random filename
  const randomFileName = `even_numbers_${Date.now()}_${Math.floor(Math.random() * 10000)}.json`;
  const filePath = path.join(directory, randomFileName);
  
  // Save the even numbers to the file
  fs.writeFileSync(filePath, JSON.stringify(evenNumbers, null, 2));
  
  console.log(`Even numbers saved to: ${filePath}`);
  return filePath;
}

// Example usage:
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30];
const savedFilePath = filterAndSaveEvenNumbers(numbers);

// Export the function for use in other modules
module.exports = { filterAndSaveEvenNumbers };