// Определяем структуру Point
const Point = struct {
    x: f32,
    y: f32,
};

// Функция main для демонстрации
pub fn main() void {
    // Создаем экземпляр структуры Point
    const p = Point{ .x = 1.0, .y = 2.0 };
    
    // Для реального вывода можно использовать std.debug.print
    // import std "std";
    // std.debug.print("Point: x={}, y={}\n", .{ p.x, p.y });
    
    // Заглушка для main, так как Zig ожидает точки входа или определения тестов
    _ = p;
}