const std = @import("std");
const Point = struct {
    x: f32,
    y: f32,
};

pub fn main() !void {
    const stdout = std.io.getStdOut().writer();
    var gpa = std.heap.GeneralPurposeAllocator(.{}){};
    defer _ = gpa.deinit();
    const allocator = gpa.allocator();

    // Создаем экземпляр структуры Point
    const my_point = Point{ .x = 3.14, .y = 2.71 };

    // Генерируем случайное имя файла
    const seed: u64 = @intCast(std.time.milliTimestamp());
    var prng = std.Random.DefaultPrng.init(seed);
    const random_num = prng.random().int(u32);
    const file_name = try std.fmt.allocPrint(allocator, "/tmp/point_data_{}.bin", .{random_num});

    // Открываем файл для записи
    var file = try std.fs.cwd().createFile(file_name, .{});

    // Сериализуем структуру в бинарный формат и записываем в файл
    // Zig не имеет встроенной сериализации, поэтому мы запишем байты напрямую.
    // Это простой способ для demonstration.
    const point_bytes = std.mem.asBytes(&my_point);
    _ = try file.writeAll(point_bytes);

    try stdout.print("Структура Point сохранена в файл: {s}\n", .{file_name});

    // Закрываем файл
    file.close();
}