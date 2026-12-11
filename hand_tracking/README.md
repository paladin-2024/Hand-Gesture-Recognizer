# Hand Movement Tracker - OpenCV Application

A computer vision application for detecting and tracking hand movements using OpenCV and MediaPipe Hands.

## Features

- Real-time hand detection and tracking
- Gesture recognition (Open hand, Peace sign, Rock on, etc.)
- Visual landmark visualization
- Desktop UI with Tkinter interface
- Event logging and status display

## Installation

### Requirements

```bash
pip install -r requirements.txt
```

Required packages:
- `opencv-python>=4.8.0`
- `numpy>=1.24.0`
- `mediapipe>=0.10.0`
- `imutils>=2.5.0`
- `Pillow>=9.0.0`

## Usage

### Option 1: Command Line Demo

Run the hand tracking demo from terminal:

```bash
cd /home/nzabanita/projects/opencv/hand_tracking
python main.py
```

Controls:
- Press `q` to quit
- View real-time hand tracking with landmarks

### Option 2: Desktop UI Application

Open a desktop window with controls and status display:

```bash
python -c "from hand_tracking.desktop_ui import run_hand_tracking_app; run_hand_tracking_app()"
```

Or create a launcher script `run_gui.py`:

```python
#!/usr/bin/env python3
from hand_tracking.desktop_ui import run_hand_tracking_app
run_hand_tracking_app()
```

Then make it executable and run:
```bash
chmod +x run_gui.py
./run_gui.py
```

### Option 3: Programmatic Usage

Import the modules directly in your Python code:

```python
from hand_tracking import HandTracker, GestureRecognizer

# Create a hand tracker
tracker = HandTracker(max_hands=2)

# Process video frame
results, landmarks = tracker.process_frame(frame)

if results > 0:
    # Draw landmarks on frame
    frame_with_landmarks = tracker.draw_landmarks(frame, num_hands=results, hand_landmarks=landmarks)
    
    # Recognize gestures
    for landmark_set in results.multi_hand_landmarks:
        recognizer = GestureRecognizer()
        gesture = recognizer.recognize_gesture(landmark_set.landmark)
        print(f"Detected gesture: {gesture}")

# Check if hand is detected
if tracker.is_hand_detected():
    landmarks = tracker.get_landmarks()
```

## Supported Gestures

- **Open Hand**: All fingers extended (5 fingers)
- **Peace Sign**: Index and middle fingers only (V sign)
- **Stop / High Five**: 4 fingers extended
- **Rock On**: 3 fingers extended
- **Fist**: No fingers extended (0 fingers)
- **Pointing**: Only index finger extended

## Configuration

Edit `config.py` to customize:

```python
# Number of hands to track
CAPTURE_WIDTH = 640
CAPTURE_HEIGHT = 480

# Gesture detection threshold (lower = more sensitive)
GESTURE_THRESHOLD = 1.5

# Video output settings
OUTPUT_DIR = "data"
OUTPUT_VIDEO_FORMAT = "mp4"
```

## Project Structure

```
hand_tracking/
├── __init__.py          # Module exports
├── config.py            # Configuration settings
├── main.py              # Command-line demo script
├── desktop_ui.py        # Desktop GUI application
├── hand_tracker.py      # Hand detection class
├── gesture_recognizer.py# Gesture recognition class
└── data/                # Output directory for recordings
```

## Dependencies

See `requirements.txt` for installation instructions.

## License

MIT License - Feel free to use and modify!
