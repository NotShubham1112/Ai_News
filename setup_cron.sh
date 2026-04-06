#!/bin/bash

# Cosmic CoWork AI - Cron Setup Guide
# Run this script to set up automated daily execution

PROJECT_PATH=$(pwd)
PYTHON_PATH=$(which python3)

echo "🌌 Cosmic CoWork AI - Cron Setup"
echo "================================="
echo
echo "Project Path: $PROJECT_PATH"
echo "Python Path: $PYTHON_PATH"
echo

# Get desired time
read -p "Enter time for daily run (format HH:MM, e.g., 09:00): " TIME_INPUT

# Parse hour and minute
HOUR=$(echo $TIME_INPUT | cut -d: -f1)
MINUTE=$(echo $TIME_INPUT | cut -d: -f2)

# Validate input
if ! [[ "$HOUR" =~ ^[0-9]{1,2}$ ]] || ! [[ "$MINUTE" =~ ^[0-9]{1,2}$ ]]; then
    echo "❌ Invalid time format"
    exit 1
fi

# Create cron job
CRON_JOB="$MINUTE $HOUR * * * cd $PROJECT_PATH && $PYTHON_PATH run.py"

echo
echo "Cron Job: $CRON_JOB"
echo

# Ask for confirmation
read -p "Add this job to crontab? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Add to crontab
    (crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -
    echo "✅ Cron job added successfully!"
    echo
    echo "View crontab:"
    crontab -l
else
    echo "❌ Cron job not added"
fi
