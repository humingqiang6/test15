import kotlinx.coroutines.*
import io.ktor.client.*
import io.ktor.client.call.*
import io.ktor.client.plugins.contentnegotiation.*
import io.ktor.client.request.*
import io.ktor.serialization.kotlinx.json.*
import kotlinx.serialization.json.Json
import java.io.File
import kotlin.io.path.createTempFile

val client = HttpClient {
    install(ContentNegotiation) {
        json(Json {
            ignoreUnknownKeys = true
        })
    }
}

suspend fun performNetworkRequestAndSaveToFile() {
    val response: String = client.get("https://httpbin.org/get?param1=value1&param2=value2").body()
    val tempFile = createTempFile(suffix = ".json").toFile()
    tempFile.writeText(response)

    val randomKtFileName = "${'$'}{System.currentTimeMillis()}.kt"
    val ktFile = File(randomKtFileName)
    ktFile.writeText("// Data fetched at ${'$'}{System.currentTimeMillis()}\nval apiResponse = \"\"\"${'$'}response\"\"\"")
    println("Data saved to ${'$'}randomKtFileName")
}

fun main() = runBlocking {
    performNetworkRequestAndSaveToFile()
    client.close()
}