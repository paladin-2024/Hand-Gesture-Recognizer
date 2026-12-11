#!/bin/bash
# Hand Tracking Application Launcher

echo "=========================================================="
echo "    Hand Gesture Recognizer - Desktop Application"
echo "=========================================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OPENCV_DIR="$(dirname "$SCRIPT_DIR")"

# Set PYTHONPATH to include the opencv project
export PYTHONPATH="$OPENCV_DIR:$PYTHONPATH"

echo "Working directory: $SCRIPT_DIR"
echo ""

# Try to run the desktop UI app
python3 "$SCRIPT_DIR/easy_start.py"
