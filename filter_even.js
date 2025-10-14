// Function to filter even numbers from an array
function filterEvenNumbers(inputArray) {
  if (!Array.isArray(inputArray)) {
    throw new Error('Input must be an array');
  }
  return inputArray.filter(num => typeof num === 'number' && num % 2 === 0);
}

// Function to save data to a file with a random name
function saveToFile(data) {
  const fs = require('fs');
  const path = require('path');

  // Generate a random filename
  const randomFileName = `output_${Math.random().toString(36).substring(2, 15)}.json`;
  const filePath = path.join('/workspace', randomFileName);

  // Write the data to the file
  fs.writeFileSync(filePath, JSON.stringify(data, null, 2));
  console.log(`Data saved to ${filePath}`);
  return filePath;
}

// Example usage:
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const evenNumbers = filterEvenNumbers(numbers);
const savedFilePath = saveToFile(evenNumbers);

console.log('Original array:', numbers);
console.log('Filtered even numbers:', evenNumbers);
console.log('File saved at:', savedFilePath);

module.exports = { filterEvenNumbers, saveToFile };