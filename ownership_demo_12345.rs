fn main() {
    // --- 示例 1: 基本的所有权转移 ---
    println!("--- 示例 1: 基本的所有权转移 ---");
    {
        let s1 = String::from("hello"); // s1 拥有这个字符串
        println!("s1: {}", s1);

        let s2 = s1; // 所有权从 s1 转移到 s2
        // println!("s1: {}", s1); // 这行代码会报错！因为 s1 不再有效
        println!("s2: {}", s2); // s2 现在拥有这个字符串
    } // s2 在这里离开作用域并被丢弃

    // --- 示例 2: 函数传参与返回 ---
    println!("\n--- 示例 2: 函数传参与返回 ---");
    {
        let s3 = String::from("world");
        println!("传入函数前 s3: {}", s3);

        let s4 = takes_and_gives_back(s3); // s3 的所有权被移入函数，然后返回给 s4
        // println!("传入函数后 s3: {}", s3); // 这行代码会报错！
        println!("函数返回后 s4: {}", s4);
    }

    // --- 示例 3: 克隆 ---
    println!("\n--- 示例 3: 克隆 ---");
    {
        let s5 = String::from("clone me");
        println!("克隆前 s5: {}", s5);

        let s6 = s5.clone(); // 创建一个全新的、独立的副本
        println!("克隆后 s5: {}", s5); // s5 仍然有效
        println!("克隆后 s6: {}", s6); // s6 是一个独立的变量
    }
}

// 函数获取一个 String 的所有权，然后将其返回
fn takes_and_gives_back(some_string: String) -> String {
    println!("函数内部接收到: {}", some_string);
    some_string // some_string 的所有权被返回
}