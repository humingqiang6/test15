import { useState } from 'react';

/**
 * A custom React Hook that manages a random value.
 * @param {*} initialValue - The initial value.
 * @returns {Array} An array containing the current value, a function to generate a new random value, and a function to reset to the initial value.
 */
function useRandom(initialValue) {
  const [value, setValue] = useState(initialValue);

  const generateRandom = (min = 0, max = 100) => {
    const randomValue = Math.random() * (max - min) + min;
    setValue(randomValue);
  };

  const reset = () => {
    setValue(initialValue);
  };

  return [value, generateRandom, reset];
}

export default useRandom;