import kotlinx.coroutines.*
import java.io.File
import java.net.URL

// 简化版的网络请求协程程序
fun main() = runBlocking {
    try {
        println("开始发起网络请求...")
        
        // 使用协程发起网络请求
        val response = fetchData()
        
        // 生成随机文件名
        val randomFileName = generateRandomFileName()
        
        // 将响应保存到随机命名的.kt文件中
        File(randomFileName).writeText(response)
        
        println("网络请求响应已保存到文件: $randomFileName")
        
    } catch (e: Exception) {
        println("发生错误: ${e.message}")
        e.printStackTrace()
    }
}

// 使用协程发起网络请求
suspend fun fetchData(): String = withContext(Dispatchers.IO) {
    val url = URL("https://httpbin.org/get")
    val connection = url.openConnection()
    connection.connect()
    connection.getInputStream().bufferedReader().readText()
}

// 生成随机文件名
fun generateRandomFileName(): String {
    val charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    val randomString = (1..10)
        .map { charset.random() }
        .joinToString("")
    return "/workspace/response_${randomString}.kt"
}