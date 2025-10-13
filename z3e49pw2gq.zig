// Определение структуры Point
const Point = struct {
    x: f32,
    y: f32,
};

// Пример использования
pub fn main() void {
    const p = Point{ .x = 3.5, .y = 7.2 };
    std.debug.print("Point: x={d}, y={d}\n", .{ p.x, p.y });
}