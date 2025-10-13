#!/bin/bash

# Check if a filename is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <filename>"
    exit 1
fi

filename="$1"

# Check if the file exists
if [ ! -f "$filename" ]; then
    echo "Error: File '$filename' does not exist."
    exit 1
fi

# Generate a unique backup filename using timestamp and nanoseconds
backup_name="${filename}_$(date +%s%N).bak"

# Create the backup
cp "$filename" "$backup_name"

echo "Backup created: $backup_name"