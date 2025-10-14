#include <iostream>
#include <vector>
#include <algorithm>
#include <fstream>
#include <string>

int main() {
    // Пример массива
    std::vector<int> arr = {3, 7, 2, 9, 1};

    // Проверка на пустой массив
    if (arr.empty()) {
        std::cout << "Массив пуст." << std::endl;
        return 1;
    }

    // Нахождение максимального элемента
    int max_val = *std::max_element(arr.begin(), arr.end());

    // Генерация случайного имени файла
    std::string filename = "result_" + std::to_string(rand()) + ".txt";

    // Сохранение результата в файл
    std::ofstream file(filename);
    if (file.is_open()) {
        file << "Максимальное число: " << max_val << std::endl;
        file.close();
        std::cout << "Результат сохранен в файл: " << filename << std::endl;
    } else {
        std::cerr << "Не удалось создать файл: " << filename << std::endl;
        return 1;
    }

    return 0;
}