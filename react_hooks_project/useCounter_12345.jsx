import { useState } from 'react';

/**
 * A custom React Hook that manages a counter state.
 * @param {number} initialValue - The initial value for the counter. Defaults to 0.
 * @returns {Array} An array containing the current count, increment function, and decrement function.
 */
function useCounter(initialValue = 0) {
  const [count, setCount] = useState(initialValue);

  const increment = () => setCount(count + 1);
  const decrement = () => setCount(count - 1);

  return [count, increment, decrement];
}

export default useCounter;