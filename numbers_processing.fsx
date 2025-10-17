// Программа на F# для обработки списка чисел
open System

// Функция для фильтрации четных чисел и вычисления суммы их квадратов
let processNumbers numbers =
    numbers
    |> List.filter (fun x -> x % 2 = 0)  // Оставить только четные числа
    |> List.map (fun x -> x * x)         // Возвести их в квадрат
    |> List.sum                          // Найти сумму

// Пример списка чисел
let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

// Обработка списка
let result = processNumbers numbers

// Вывод результата
printfn "Исходный список: %A" numbers
printfn "Сумма квадратов четных чисел: %d" result

// Дополнительная обработка: нахождение максимального значения в списке
let maxNumber = List.max numbers
printfn "Максимальное число в списке: %d" maxNumber