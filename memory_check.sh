#!/bin/bash

# Script to check system memory usage
echo "Memory Usage Report - $(date)"
echo "================================="

# Display memory information using free command
free -h

echo ""
echo "Detailed Memory Information:"
echo "------------------------------"
cat /proc/meminfo | grep -E "MemTotal|MemFree|MemAvailable|Buffers|Cached"

echo ""
echo "Top 5 processes using most memory:"
echo "-----------------------------------"
ps aux --sort=-%mem | head -6

# Save the report to a timestamped file
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
REPORT_FILE="memory_report_$TIMESTAMP.txt"
echo "Generating detailed report in $REPORT_FILE..."

{
    echo "Memory Usage Report - $(date)"
    echo "================================="
    free -h
    echo ""
    echo "Detailed Memory Information:"
    echo "------------------------------"
    cat /proc/meminfo | grep -E "MemTotal|MemFree|MemAvailable|Buffers|Cached"
    echo ""
    echo "Top 10 processes using most memory:"
    echo "-----------------------------------"
    ps aux --sort=-%mem | head -11
} > "$REPORT_FILE"

echo ""
echo "Detailed report saved to $REPORT_FILE"