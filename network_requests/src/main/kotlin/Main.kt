import kotlinx.coroutines.*
import io.ktor.client.*
import io.ktor.client.engine.cio.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import java.io.File
import kotlin.io.path.createTempFile

fun main() = runBlocking {
    val client = HttpClient(CIO)

    try {
        val response: HttpResponse = client.get("https://httpbin.org/get")
        val responseText = response.bodyAsText()

        val tempFile = createTempFile(suffix = ".kt").toFile()
        println("Saving response to temporary file: ${tempFile.absolutePath}")
        tempFile.writeText(responseText)

        println("Response saved successfully.")
    } catch (e: Exception) {
        println("An error occurred: ${e.message}")
    } finally {
        client.close()
    }
}