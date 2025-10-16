import java.io.*;
import java.net.*;
import java.util.*;

public class NetworkRequestDemo {
    public static void main(String[] args) {
        System.out.println("开始发起网络请求...");
        
        try {
            // 发起网络请求
            URL url = new URL("https://httpbin.org/json");
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();
            connection.setRequestMethod("GET");
            connection.setConnectTimeout(5000); // 5秒连接超时
            connection.setReadTimeout(5000);    // 5秒读取超时
            
            int responseCode = connection.getResponseCode();
            if (responseCode == HttpURLConnection.HTTP_OK) {
                // 读取响应
                BufferedReader reader = new BufferedReader(new InputStreamReader(connection.getInputStream()));
                StringBuilder response = new StringBuilder();
                String line;
                
                while ((line = reader.readLine()) != null) {
                    response.append(line);
                    response.append("\n");
                }
                reader.close();
                
                // 生成随机文件名
                String randomFileName = "response_" + UUID.randomUUID().toString() + ".kt";
                String filePath = "/workspace/" + randomFileName;
                
                // 将结果保存到文件
                FileWriter fileWriter = new FileWriter(filePath);
                fileWriter.write("// Network request result saved at: " + new Date() + "\n");
                fileWriter.write("// Request URL: " + url.toString() + "\n");
                fileWriter.write("val networkResponse = \"\"\"\n");
                fileWriter.write(response.toString());
                fileWriter.write("\n\"\"\"");
                fileWriter.close();
                
                System.out.println("网络请求成功！结果已保存到: " + filePath);
                
            } else {
                System.out.println("HTTP请求失败，响应码: " + responseCode);
            }
            
            connection.disconnect();
            
        } catch (Exception e) {
            System.out.println("网络请求失败: " + e.getMessage());
            e.printStackTrace();
        }
        
        System.out.println("程序执行完成！");
    }
}