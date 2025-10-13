#!/bin/bash

# Generate a random filename
randomFileName="processes_${RANDOM}.txt"

# Get the list of processes and save to the randomly named file
ps aux > "$randomFileName"

echo "Process list saved to $randomFileName"