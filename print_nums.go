package main

import (
	"fmt"
	"time"
)

func printNumbers() {
	for i := 1; i <= 10; i++ {
		fmt.Println(i)
		time.Sleep(100 * time.Millisecond) // Add a small delay to see the concurrent execution
	}
}

func main() {
	go printNumbers() // Start the function as a goroutine
	printNumbers()    // Run the same function in the main goroutine
	// Sleep to allow the goroutine to finish before the main function exits
	time.Sleep(2 * time.Second)
}