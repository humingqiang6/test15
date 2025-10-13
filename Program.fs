open System
open System.IO

// Функция для обработки списка чисел
let processNumbers numbers =
    numbers
    |> List.map (fun x -> x * x) // Возведение в квадрат
    |> List.filter (fun x -> x > 10) // Оставить только те, что больше 10

// Генерация случайного имени файла
let getRandomFileName extension =
    let chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    let random = Random()
    let fileName = 
        [| 1..10 |] // Длина имени файла
        |> Array.map (fun _ -> chars.[random.Next chars.Length])
        |> System.String
    sprintf "%s%s" fileName extension

[<EntryPoint>]
let main argv =
    let originalList = [1; 2; 3; 4; 5; 6]
    let processedList = processNumbers originalList

    printfn "Original list: %A" originalList
    printfn "Processed list: %A" processedList

    let fileName = getRandomFileName ".txt"
    let filePath = Path.Combine(Directory.GetCurrentDirectory(), fileName)

    // Сохранение в файл
    File.WriteAllLines(filePath, [|"Original: "; yield! originalList |> List.map string; "Processed: "; yield! processedList |> List.map string|])

    printfn "Results saved to %s" filePath
    0