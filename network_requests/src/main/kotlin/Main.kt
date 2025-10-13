import kotlinx.coroutines.*
import io.ktor.client.*
import io.ktor.client.engine.cio.*
import io.ktor.client.request.*
import java.io.File

fun main() = runBlocking {
    val client = HttpClient(CIO)

    try {
        val response: String = client.get("https://httpbin.org/get") {
            headers.append("User-Agent", "Kotlin Coroutine Client")
        }.bodyAsText()

        val randomFileName = "NetworkResponse_${System.currentTimeMillis()}.kt"
        val file = File(randomFileName)
        file.writeText(response)
        println("Response saved to $randomFileName")

    } catch (e: Exception) {
        println("An error occurred: ${e.message}")
    } finally {
        client.close()
    }
}