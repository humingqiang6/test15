import 'dart:io';
import 'dart:convert';
import 'dart:math';

Future<void> fetchAndSaveData(String url, String filePath) async {
  try {
    print('Fetching data from $url...');
    // 模拟网络请求，返回一个包含用户信息的JSON字符串
    // 在实际应用中，这里会使用 http 包进行真正的网络调用
    await Future.delayed(Duration(seconds: 1)); // 模拟网络延迟
    final jsonData = '{"users": [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]}';

    // 将数据写入文件
    final file = File(filePath);
    await file.writeAsString(jsonData);
    print('Data successfully saved to $filePath');
  } catch (e) {
    print('An error occurred: $e');
    rethrow; // 重新抛出异常，以便调用者可以处理
  }
}

void main() async {
  // 生成随机文件名
  const chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  final random = Random();
  final randomString = List.generate(10, (index) => chars[random.nextInt(chars.length)]).join();
  final fileName = '${randomString}.dart';
  final filePath = '/workspace/$fileName';

  await fetchAndSaveData('https://example.com/api/users', filePath);
}
