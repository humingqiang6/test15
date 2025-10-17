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
    std::uniform_int_distribution<> dis(100000, 999999); // 生成6位随机数
    
    std::ostringstream oss;
    oss << "swap_result_" << dis(gen) << extension;
    return oss.str();
}

// 将交换后的值保存到随机命名的文件中
template<typename T>
bool save_swap_result(T& a, T& b, const std::string& filename) {
    std::ofstream file(filename);
    if (!file.is_open()) {
        return false;
    }
    
    file << "After swap:" << std::endl;
    file << "Value A: " << a << std::endl;
    file << "Value B: " << b << std::endl;
    
    file.close();
    return true;
}

// 重载版本，使用默认随机文件名
template<typename T>
bool save_swap_result(T& a, T& b) {
    std::string filename = generate_random_filename();
    return save_swap_result(a, b, filename);
}

int main() {
    // 测试整数交换
    int x = 10, y = 20;
    std::cout << "Before swap: x = " << x << ", y = " << y << std::endl;
    swap_values(x, y);
    std::cout << "After swap: x = " << x << ", y = " << y << std::endl;
    
    // 保存结果到随机命名的文件
    bool result = save_swap_result(x, y);
    if (result) {
        std::cout << "Swap result saved to a random file." << std::endl;
    } else {
        std::cout << "Failed to save swap result." << std::endl;
    }
    
    // 测试浮点数交换
    double a = 3.14, b = 2.71;
    std::cout << "\nBefore swap: a = " << a << ", b = " << b << std::endl;
    swap_values(a, b);
    std::cout << "After swap: a = " << a << ", b = " << b << std::endl;
    
    // 保存结果到指定的随机命名文件
    std::string filename = generate_random_filename(".dat");
    result = save_swap_result(a, b, filename);
    if (result) {
        std::cout << "Swap result saved to: " << filename << std::endl;
    } else {
        std::cout << "Failed to save swap result." << std::endl;
    }
    
    // 测试字符串交换
    std::string str1 = "Hello", str2 = "World";
    std::cout << "\nBefore swap: str1 = " << str1 << ", str2 = " << str2 << std::endl;
    swap_values(str1, str2);
    std::cout << "After swap: str1 = " << str1 << ", str2 = " << str2 << std::endl;
    
    // 保存结果到随机命名的文件
    result = save_swap_result(str1, str2);
    if (result) {
        std::cout << "Swap result saved to a random file." << std::endl;
    } else {
        std::cout << "Failed to save swap result." << std::endl;
    }
    
    return 0;
}