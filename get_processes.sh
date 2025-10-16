#!/bin/bash

# Script to get a list of processes and save to a file with a random name

# Generate a random filename
random_name=$(mktemp --suffix=.txt)

# Get the list of processes and save to the file
ps aux > "$random_name"

echo "Process list saved to $random_name"