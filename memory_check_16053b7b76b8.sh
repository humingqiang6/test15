#!/bin/bash

# 脚本：检查系统内存使用情况
# 作者：AI助手
# 创建日期：$(date)

echo "系统内存使用情况报告"
echo "====================="
echo "生成时间: $(date)"
echo ""

# 使用 free 命令获取内存信息
echo "总内存、已用内存、可用内存："
free -h
echo ""

# 显示内存使用百分比
echo "内存使用百分比："
free | awk 'NR==2{printf "内存使用率: %.2f%%\n", $3*100/$2}'

# 显示详细内存信息
echo ""
echo "详细内存信息："
cat /proc/meminfo | grep -E "(MemTotal|MemFree|MemAvailable|Buffers|Cached)" | while read line; do
    echo "$line"
done

echo ""
echo "完成内存使用情况检查"