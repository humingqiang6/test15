#!/bin/bash

# 内存使用情况报告
# 生成时间: $(date)

echo "内存使用情况:"
free -h

echo ""
echo "详细内存信息:"
cat /proc/meminfo

