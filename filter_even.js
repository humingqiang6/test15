// filter_even.js
// This script defines a function to filter even numbers from an array and saves the result to a randomly named file.

const fs = require('fs');
const path = require('path');

/**
 * Filters even numbers from an input array and writes them to a randomly named JSON file.
 * @param {number[]} inputArray - The array of numbers to filter.
 * @param {string} outputDir - The directory to save the file in. Defaults to the current directory.
 * @returns {string} The name of the file that was created.
 */
function filterAndSaveEvenNumbers(inputArray, outputDir = '.') {
    // Filter the array to get only even numbers
    const evenNumbers = inputArray.filter(num => num % 2 === 0);

    // Generate a random filename
    const randomFileName = `even_numbers_${Math.floor(Math.random() * 1000000)}.json`;
    const filePath = path.join(outputDir, randomFileName);

    // Convert the result to a JSON string
    const jsonString = JSON.stringify(evenNumbers);

    // Write the JSON string to the file
    fs.writeFileSync(filePath, jsonString);

    console.log(`Filtered even numbers and saved to: ${filePath}`);
    return randomFileName;
}

// Example usage:
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
filterAndSaveEvenNumbers(numbers, '/workspace');
