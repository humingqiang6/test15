-- 定义一个递归函数来计算列表的长度
myLength :: [a] -> Int
myLength [] = 0
myLength (x:xs) = 1 + myLength xs

-- 示例用法
main = do
    print $ myLength [1, 2, 3, 4, 5]  -- 输出 5
    print $ myLength "hello"          -- 输出 5
    print $ myLength []              -- 输出 0