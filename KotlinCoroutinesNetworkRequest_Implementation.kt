import kotlinx.coroutines.*
import java.io.File
import java.net.URL

/**
 * 使用Kotlin协程发起网络请求并将结果保存到随机命名的.kt文件中
 */
fun main() = runBlocking {
    try {
        // 发起网络请求
        val response = fetchWebContent("https://httpbin.org/get")
        
        // 生成随机文件名
        val randomFileName = generateRandomFileName()
        
        // 将响应保存到随机命名的.kt文件中
        saveToFile(response, randomFileName)
        
        println("网络请求响应已保存到文件: $randomFileName")
    } catch (e: Exception) {
        println("发生错误: ${e.message}")
        e.printStackTrace()
    }
}

/**
 * 使用协程发起网络请求的函数
 */
suspend fun fetchWebContent(url: String): String = withContext(Dispatchers.IO) {
    try {
        val connection = URL(url).openConnection()
        connection.connect()
        connection.getInputStream().bufferedReader().readText()
    } catch (e: Exception) {
        throw Exception("网络请求失败: ${e.message}")
    }
}

/**
 * 生成随机文件名的函数
 */
fun generateRandomFileName(): String {
    val charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    val randomString = (1..10)
        .map { charset.random() }
        .joinToString("")
    return "/workspace/response_${randomString}.kt"
}

/**
 * 保存内容到文件的函数
 */
fun saveToFile(content: String, fileName: String) {
    val file = File(fileName)
    file.writeText(content)
}