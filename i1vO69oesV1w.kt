/**
 * Фильтрует список строк, возвращая только те, длина которых больше или равна заданному порогу.
 * @param inputList Список строк для фильтрации.
 * @param minLength Минимальная длина строки для включения в результат. По умолчанию 3.
 * @return Отфильтрованный список строк.
 */
fun filterStringsByMinLength(inputList: List<String>, minLength: Int = 3): List<String> {
    return inputList.filter { it.length >= minLength }
}

// Пример использования
fun main() {
    val strings = listOf("a", "bb", "ccc", "dddd", "eeeee")
    val filteredStrings = filterStringsByMinLength(strings)
    println(filteredStrings) // Выведет: [ccc, dddd, eeeee]
}