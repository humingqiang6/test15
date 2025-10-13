// Function to filter even numbers from an array
function filterEvenNumbers(inputArray) {
  if (!Array.isArray(inputArray)) {
    throw new Error("Input must be an array.");
  }
  return inputArray.filter(num => typeof num === 'number' && num % 2 === 0);
}

// Function to save data to a file with a random name
function saveToFile(data) {
  const fs = require('fs');
  const os = require('os');
  const path = require('path');

  // Generate a random filename
  const randomFileName = `output_${Math.floor(Math.random() * 1000000)}.json`;
  const filePath = path.join(os.tmpdir(), randomFileName);

  // Write the data to the file
  fs.writeFileSync(filePath, JSON.stringify(data, null, 2));
  console.log(`Data saved to ${filePath}`);
  return filePath;
}

// Example usage:
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const evenNumbers = filterEvenNumbers(numbers);
const savedFilePath = saveToFile(evenNumbers);

console.log("Filtered even numbers:", evenNumbers);