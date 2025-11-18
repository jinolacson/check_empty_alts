#!/bin/bash

source venv/bin/activate

echo "Select an option:"
echo "1. Run Check Missing Alt Tool"
echo "2. Run Check Semantics Tool"
read -p "Enter your choice: " choice

if [ "$choice" -eq 1 ]; then
    python check_missing_alt.py
elif [ "$choice" -eq 2 ]; then
    python check_semantics.py
else
    echo "Invalid choice. Exiting."
fi
