const std = @import("std");
const Point = struct {
    x: f32,
    y: f32,
};

pub fn main() !void {
    const point = Point{ .x = 3.5, .y = 7.2 };
    
    // Генерируем случайное имя файла
    var seed: u64 = @intCast(std.time.milliTimestamp());
    var prng = std.rand.DefaultPrng.init(seed);
    var random = prng.random();
    
    // Создаем имя файла из случайных символов
    var file_name_buffer: [16]u8 = undefined;
    const charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    for (&file_name_buffer) |*byte| {
        byte.* = charset[random.uintAtMost(usize, charset.len - 1)];
    }
    
    // Добавляем расширение .dat
    var file_name: [20]u8 = undefined;
    @memcpy(file_name[0..16], &file_name_buffer);
    @memcpy(file_name[16..20], ".dat");
    
    // Открываем файл для записи
    const file = try std.fs.cwd().createFile(&file_name, .{});
    defer file.close();
    
    // Записываем точку в файл
    try file.writeAll(std.mem.asBytes(&point));
    
    std.debug.print("Точка сохранена в файл: {s}\n", .{&file_name});
}