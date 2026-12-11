#!/bin/bash

# Hand Tracking Application - Startup Script
echo "=========================================================="
echo "    Hand Movement Tracker - OpenCV & MediaPipe"
echo "=========================================================="
echo ""

HAND_TRACKING_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Working directory: $HAND_TRACKING_DIR"
echo ""

# Check if dependencies are installed
if ! python3 -c "import cv2" 2>/dev/null; then
    echo "Warning: OpenCV not installed. Installing now..."
    pip3 install opencv-python numpy mediapipe Pillow imutils
else
    echo "✓ Dependencies found"
fi

echo ""
echo "Running Hand Tracking Desktop UI..."
echo "Make sure camera permissions are granted!"
echo ""

# Run the GUI application
python3 "$HAND_TRACKING_DIR/run_gui.py"
