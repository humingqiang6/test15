fn main() {
    // 基本所有权示例
    println!("--- 基本所有权示例 ---");
    {
        let s1 = String::from("hello"); // s1 获得 "hello" 的所有权
        println!("s1: {}", s1);

        let s2 = s1; // 所有权从 s1 移动到 s2，s1 不再有效
        // println!("s1: {}", s1); // 如果取消注释，这行代码会导致编译错误！
        println!("s2: {}", s2);
    } // s2 离开作用域，其值被丢弃 (dropped)

    // 函数与所有权
    println!("\n--- 函数与所有权 ---");
    {
        let s3 = String::from("world");
        println!("s3 在转移前: {}", s3);
        takes_ownership(s3); // s3 的所有权被转移给函数 takes_ownership
        // println!("s3 在转移后: {}", s3); // s3 在此处不再有效

        let x = 5;
        println!("x 在转移前: {}", x);
        makes_copy(x); // x 是 Copy 类型，值被复制，x 仍然有效
        println!("x 在转移后: {}", x);
    }

    // 返回值与所有权
    println!("\n--- 返回值与所有权 ---");
    {
        let s4 = gives_ownership(); // gives_ownership 将所有权移交给 s4
        println!("s4 接收到所有权: {}", s4);

        let s5 = String::from("from main");
        println!("s5 在转移前: {}", s5);
        let s6 = takes_and_gives_back(s5); // s5 的所有权被移入函数，然后所有权被移出并赋给 s6
        // println!("s5 在转移后: {}", s5); // s5 在此处不再有效
        println!("s6 接收到所有权: {}", s6);
    }
}

// 这个函数获取一个 String 的所有权
fn takes_ownership(some_string: String) {
    println!("函数中接收到的字符串: {}", some_string);
} // some_string 在这里离开作用域并被丢弃

// 这个函数接收一个 Copy 类型的值
fn makes_copy(some_integer: i32) {
    println!("函数中接收到的整数: {}", some_integer);
} // some_integer 在这里离开作用域，但因为是 Copy 类型，所以不会发生任何事

// 这个函数返回一个 String，所有权被移出函数
fn gives_ownership() -> String {
    let some_string = String::from("from function");
    some_string // some_string 的所有权被返回并移交给调用者
}

// 这个函数接收一个 String，然后返回一个 String
fn takes_and_gives_back(a_string: String) -> String {
    a_string // a_string 被返回，所有权移交给调用者
}