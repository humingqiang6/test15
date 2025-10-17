import asyncio
import aiohttp
import random
import string
import os

async def fetch_web_content(session, url):
    """模拟Kotlin协程网络请求函数"""
    async with session.get(url) as response:
        return await response.text()

def generate_random_filename():
    """生成随机文件名，模拟Kotlin版本"""
    charset = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(charset) for _ in range(10))
    return f"/workspace/response_{random_string}.kt"

async def main():
    """模拟完整的Kotlin协程网络请求流程"""
    print("开始发起网络请求...")
    
    async with aiohttp.ClientSession() as session:
        # 模拟使用协程发起网络请求
        response = await fetch_web_content(session, "https://httpbin.org/get")
        
        # 生成随机文件名
        random_filename = generate_random_filename()
        
        # 将响应保存到随机命名的.kt文件中
        with open(random_filename, 'w', encoding='utf-8') as f:
            f.write(response)
        
        print(f"网络请求响应已保存到文件: {random_filename}")
        print(f"文件内容长度: {len(response)} 字符")

if __name__ == "__main__":
    # 运行异步主函数，模拟Kotlin的runBlocking
    asyncio.run(main())