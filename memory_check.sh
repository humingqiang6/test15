#!/bin/bash

# 检查系统内存使用情况并保存到随机命名的.sh文件中

# 获取内存使用情况
memory_info=$(free -h)

# 获取当前时间戳用于生成随机文件名
timestamp=$(date +%s%N)

# 生成随机文件名
random_filename="memory_usage_$timestamp.sh"

# 将内存信息保存到随机命名的文件中
cat << 'EOF' > "$random_filename"
#!/bin/bash

# 内存使用情况报告
# 生成时间: $(date)

echo "内存使用情况:"
free -h

echo ""
echo "详细内存信息:"
cat /proc/meminfo

EOF

# 设置新文件的执行权限
chmod +x "$random_filename"

echo "内存使用情况已保存到: $random_filename"
echo "文件内容如下:"
echo "-----------------------------"
cat "$random_filename"