#!/bin/bash

# 获取总内存、已用内存和可用内存（以MB为单位）
total_memory=$(free -m | awk 'NR==2{print $2}')
used_memory=$(free -m | awk 'NR==2{print $3}')
available_memory=$(free -m | awk 'NR==2{print $4}')

# 计算内存使用百分比
memory_usage_percentage=$(free | awk 'NR==2{printf "%.2f", $3*100/$2}')

# 输出内存使用情况
echo "系统内存使用情况报告"
echo "--------------------"
echo "总内存: ${total_memory} MB"
echo "已用内存: ${used_memory} MB"
echo "可用内存: ${available_memory} MB"
echo "内存使用率: ${memory_usage_percentage}%"
echo "--------------------"

# 根据使用率给出警告（如果超过80%）
if (( $(echo "$memory_usage_percentage > 80" | bc -l) )); then
    echo "警告: 内存使用率超过80%！"
else
    echo "内存使用情况正常。"
fi