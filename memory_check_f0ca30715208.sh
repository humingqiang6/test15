#!/bin/bash

# 脚本：检查系统内存使用情况
# 作者：Assistant
# 日期：$(date)

echo "系统内存使用情况报告"
echo "生成时间: $(date)"
echo "========================================"

# 使用free命令获取内存信息
free -h

echo "========================================"
echo "详细内存信息:"
cat /proc/meminfo | grep -E "(MemTotal|MemFree|MemAvailable|Buffers|Cached|SwapTotal|SwapFree)"

echo "========================================"
echo "内存使用率百分比:"
MEMORY_PERCENTAGE=$(free | awk 'NR==2{printf "%.2f", $3*100/$2}')
echo "内存使用率: ${MEMORY_PERCENTAGE}%"

echo "========================================"
echo "完成"