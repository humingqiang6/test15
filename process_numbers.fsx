open System
open System.IO

// Function to process a list of numbers
let processNumbers numbers =
    numbers
    |> List.map (fun x -> x * x + 1) // Square each number and add 1
    |> List.filter (fun x -> x > 10) // Keep only numbers greater than 10
    |> List.sort // Sort the results

// Generate a random filename
let generateRandomFileName extension =
    let chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    let random = Random()
    let randomString = 
        [|1..10|] 
        |> Array.map (fun _ -> chars.[random.Next(chars.Length)])
        |> System.String.Concat
    sprintf "%s%s" randomString extension

// Main execution
let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]
let processedNumbers = processNumbers numbers

let fileName = generateRandomFileName ".txt"
let filePath = Path.Combine(Directory.GetCurrentDirectory(), fileName)

// Write the results to the file
let content = sprintf "Original numbers: %A\nProcessed numbers: %A" numbers processedNumbers
File.WriteAllText(filePath, content)

printfn "Original numbers: %A" numbers
printfn "Processed numbers: %A" processedNumbers
printfn "Results saved to: %s" filePath