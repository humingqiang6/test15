// Программа F# для обработки списка чисел

open System

// Входной список чисел
let numbers = [ 1; 2; 3; 4; 5; 6; 7; 8; 9; 10 ]

// Функция для вычисления квадрата числа
let square x = x * x

// Функция для фильтрации четных чисел
let isEven x = x % 2 = 0

// Применяем фильтрацию и преобразование
let processedNumbers = 
    numbers
    |> List.filter isEven  // Оставляем только четные
    |> List.map square      // Возводим в квадрат

// Выводим результаты в консоль
printfn "Оригинальный список: %A" numbers
printfn "Четные числа, возведенные в квадрат: %A" processedNumbers

// Сохраняем результат в файл
let fileName = "output_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt"
use file = new System.IO.StreamWriter(fileName)
file.WriteLine("Результат обработки списка чисел:")
file.WriteLine(sprintf "Оригинальный список: %A" numbers)
file.WriteLine(sprintf "Четные числа, возведенные в квадрат: %A" processedNumbers)

printfn "Результаты сохранены в файл: %s" fileName