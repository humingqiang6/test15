// This is a template for a Kotlin coroutine network request.
// It uses kotlinx.coroutines and a mock network call.
import kotlinx.coroutines.*

// Mock network call function
suspend fun performNetworkCall(): String {
    delay(1000) // Simulate network delay
    return "SUCCESS: Data fetched from network!"
}

fun main() = runBlocking {
    println("Initiating network request...")
    val result = try {
        withTimeout(5000) { // Set a timeout of 5 seconds
            performNetworkCall()
        }
    } catch (e: TimeoutCancellationException) {
        "ERROR: Network request timed out!"
    } catch (e: Exception) {
        "ERROR: Network request failed with exception: ${e.message}"
    }
    println(result)
}