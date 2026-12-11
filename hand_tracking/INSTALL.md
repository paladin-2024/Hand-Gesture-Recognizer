# Installation Guide

## Quick Install

```bash
cd /home/nzabanita/projects/opencv/hand_tracking
pip install -r requirements.txt
```

Then run the app:

```bash
python main.py              # Terminal demo
# OR
python run_gui.py           # Desktop window
```

## Full Setup Steps

### 1. Install Python Dependencies

```bash
pip install opencv-python>=4.8.0 numpy>=1.24.0 mediapipe>=0.10.0 Pillow>=9.0.0 imutils>=2.5.0
```

### 2. Test Installation

```bash
python test_hand_tracking.py
```

Expected output: All tests passed!

### 3. Run the Application

#### Terminal Demo (Command Line)
```bash
python main.py
```
- Shows real-time video with hand tracking
- Press 'q' to quit
- Displays landmarks and detection status

#### Desktop UI Window
```bash
python run_gui.py
```
- Opens a desktop window with controls
- Shows camera view on left
- Displays gesture recognition on right
- Includes event log at bottom
- Has Start/Stop buttons

## Troubleshooting

### Camera Permission Error

If you see "Could not open camera":

1. **Linux**: Add yourself to video group:
```bash
sudo usermod -aG video $USER
# Log out and log back in
```

2. Or try different camera index:
```python
from hand_tracking.desktop_ui import HandTrackingApp
app = HandTrackingApp()
# Try camera 1, 2, etc. instead of 0
app.camera = cv2.VideoCapture(1)  # or cv2.VideoCapture(2)
```

### MediaPipe Model Loading Error

If you see errors loading hand_landmarker.model:

```bash
python -m mediapipe.tasks.python.examples.keypoint_detector
```

Or download the model manually from:
https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

Place it in `hand_tracking/data/` directory.

### Performance Issues

If tracking is slow or choppy:

1. Reduce resolution in config.py:
```python
CAPTURE_WIDTH = 320      # Instead of 640
CAPTURE_HEIGHT = 240     # Instead of 480
```

2. Set model_complexity to 0 (fastest):
```python
hands = mp_hands.Hands(model_complexity=0)
```

## Output Data

Processed frames are saved in:
- `hand_tracking/data/` - for video recordings
- Configured via `config.py::OUTPUT_DIR`

## Example Usage

### Basic Detection

```python
from hand_tracking import HandTracker

tracker = HandTracker()

# Process video frame
results, landmarks = tracker.process_frame(frame)

if results > 0:
    # Draw on frame
    annotated_frame = tracker.draw_landmarks(frame, num_hands=results)
    
    print(f"Detected {results} hand(s)")

print(tracker.is_hand_detected())
```

### Gesture Recognition

```python
from hand_tracking import GestureRecognizer
import numpy as np

recognizer = GestureRecognizer()

# Recognize gesture from landmarks
gesture_name = recognizer.recognize_gesture(landmarks)
print(f"Detected: {gesture_name}")
```

## Project Structure

```
hand_tracking/
├── __init__.py          # Module exports
├── config.py            # Configuration
├── main.py              # Terminal demo script
├── desktop_ui.py        # Desktop GUI application
├── hand_tracker.py      # Hand detection logic
├── gesture_recognizer.py# Gesture recognition
├── requirements.txt     # Python dependencies
├── run_gui.py           # GUI launcher
├── test_hand_tracking.py# Test script
├── README.md            # Documentation
└── INSTALL.md           # This file
```

## License

MIT License - Free to use and modify!
