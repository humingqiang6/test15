import { useState } from 'react';

/**
 * 自定义Hook: useCounter
 * 用于管理一个数字计数器的状态。
 * @param {number} initialValue - 计数器的初始值，默认为 0。
 * @returns {object} - 包含当前计数器值、增加、减少和重置函数的对象。
 */
export const useCounter = (initialValue = 0) => {
  const [count, setCount] = useState(initialValue);

  const increment = () => setCount(prevCount => prevCount + 1);
  const decrement = () => setCount(prevCount => prevCount - 1);
  const reset = () => setCount(initialValue);

  return { count, increment, decrement, reset };
};