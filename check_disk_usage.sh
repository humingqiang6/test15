#!/bin/bash

# Check disk usage and alert if over 80%
usage=$(df / | grep -v Filesystem | awk '{print $5}' | sed 's/%//g')

if [ "$usage" -gt 80 ]; then
  echo "ALERT: Disk usage is over 80% ($usage%)"
  # You can add more actions here, like sending an email or logging to a file
else
  echo "Disk usage is normal ($usage%)"
fi