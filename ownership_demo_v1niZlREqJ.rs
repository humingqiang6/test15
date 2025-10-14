fn main() {
    // --- Ownership Demo ---

    // 1. Basic ownership transfer
    println!("--- Basic Ownership Transfer ---");
    let s1 = String::from("hello");
    let s2 = s1; // Ownership of the data in s1 is moved to s2. s1 is no longer valid.
    // println!("{}", s1); // This would cause a compile-time error!
    println!("s2 is now '{}'", s2);

    // 2. Ownership with functions
    println!("\n--- Ownership with Functions ---");
    let s3 = String::from("world");
    takes_ownership(s3); // Ownership of the value in s3 is moved into the function.
    // println!("{}", s3); // This would also cause a compile-time error!

    let x = 5;
    makes_copy(x); // x is a Copy type, so the value is copied, not moved.
    println!("x is still usable after the function call: {}", x); // This works fine.

    // 3. Returning values and scope
    println!("\n--- Returning Values and Scope ---");
    let s4 = gives_ownership(); // The function gives ownership of its return value to s4.
    println!("s4 received ownership of: '{}'", s4);

    let s5 = String::from("take and give back");
    let s6 = takes_and_gives_back(s5); // s5 is moved into the function, and the return value is moved to s6.
    // println!("{}", s5); // This would cause a compile-time error!
    println!("s6 received ownership of: '{}'", s6);
}

// This function takes ownership of a String.
fn takes_ownership(some_string: String) {
    println!("Took ownership and printed: {}", some_string);
    // `some_string` goes out of scope here and `drop` is called. The memory is freed.
}

// This function takes a copy of a Copy type (like i32).
fn makes_copy(some_integer: i32) {
    println!("Made a copy and printed the integer: {}", some_integer);
    // `some_integer` goes out of scope, but since it's a Copy type, nothing special happens.
}

// This function gives ownership of a new String to the caller.
fn gives_ownership() -> String {
    let some_string = String::from("yours");
    some_string // The ownership of `some_string` is returned and moved to the calling function.
}

// This function takes ownership of a String and then returns it back to the caller.
fn takes_and_gives_back(a_string: String) -> String {
    println!("Processing string: {}", a_string);
    a_string // The ownership of `a_string` is returned to the calling function.
}