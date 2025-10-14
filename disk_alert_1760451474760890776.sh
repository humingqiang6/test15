#!/bin/bash

# Script to check disk usage and alert if over 80%

THRESHOLD=80

# Get the disk usage percentage for the root filesystem
USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage is greater than the threshold
if [ "$USAGE" -gt "$THRESHOLD" ]; then
  echo "ALERT: Disk usage is ${USAGE}% which is above the ${THRESHOLD}% threshold!"
  # Optionally, you could send an email or log this event here
else
  echo "Disk usage is ${USAGE}%, which is within acceptable limits."
fi