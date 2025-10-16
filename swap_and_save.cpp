#include <iostream>
#include <fstream>
#include <string>
#include <random>
#include <sstream>

// 模板函数：交换两个变量的值
template<typename T>
void swap_values(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

// 生成随机文件名
std::string generate_random_filename(const std::string& extension = ".txt") {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(10000, 99999);
    
    std::ostringstream oss;
    oss << "swap_result_" << dis(gen) << extension;
    return oss.str();
}

// 模板函数：交换两个变量并将结果保存到随机命名的文件中
template<typename T>
void swap_and_save(T& a, T& b, const std::string& variable_name_a = "a", const std::string& variable_name_b = "b") {
    std::cout << "交换前: " << variable_name_a << " = " << a << ", " << variable_name_b << " = " << b << std::endl;
    
    // 交换值
    swap_values(a, b);
    
    std::cout << "交换后: " << variable_name_a << " = " << a << ", " << variable_name_b << " = " << b << std::endl;
    
    // 生成随机文件名
    std::string filename = generate_random_filename(".txt");
    
    // 将结果保存到文件
    std::ofstream file(filename);
    if (file.is_open()) {
        file << "Swap Result:\n";
        file << variable_name_a << " = " << a << "\n";
        file << variable_name_b << " = " << b << "\n";
        file.close();
        std::cout << "结果已保存到文件: " << filename << std::endl;
    } else {
        std::cerr << "无法创建文件: " << filename << std::endl;
    }
}

// 示例用法
int main() {
    // 测试整数
    int x = 10, y = 20;
    std::cout << "=== 整数交换 ===" << std::endl;
    swap_and_save(x, y, "x", "y");
    
    std::cout << std::endl;
    
    // 测试浮点数
    double a = 3.14, b = 2.71;
    std::cout << "=== 浮点数交换 ===" << std::endl;
    swap_and_save(a, b, "a", "b");
    
    std::cout << std::endl;
    
    // 测试字符串
    std::string str1 = "Hello", str2 = "World";
    std::cout << "=== 字符串交换 ===" << std::endl;
    swap_and_save(str1, str2, "str1", "str2");
    
    return 0;
}