import 'dart:io';
import 'dart:math';
import 'package:http/http.dart' as http;

/// 异步函数：获取网络数据并保存到随机命名的.dart文件中
Future<String> fetchAndSaveNetworkData(String url) async {
  try {
    // 使用http包获取网络数据
    final response = await http.get(Uri.parse(url));
    
    if (response.statusCode == 200) {
      // 成功获取数据
      final responseBody = response.body;
      
      // 生成随机文件名
      final random = Random();
      final randomFileName = 'data_${random.nextInt(100000)}.dart';
      
      // 创建文件并写入数据
      final file = File('$randomFileName');
      await file.writeAsString(responseBody);
      
      print('数据已保存到文件: $randomFileName');
      return randomFileName;
    } else {
      throw Exception('请求失败，状态码: ${response.statusCode}');
    }
  } catch (e) {
    print('获取或保存数据时出错: $e');
    rethrow;
  }
}

/// 使用示例
Future<void> main() async {
  try {
    // 示例：获取JSONPlaceholder API的数据
    final fileName = await fetchAndSaveNetworkData('https://jsonplaceholder.typicode.com/posts/1');
    print('操作完成，文件名: $fileName');
  } catch (e) {
    print('执行过程中发生错误: $e');
  }
}