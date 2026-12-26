# Hand Gesture Recognizer

Real-time hand tracking and gesture recognition from a webcam, using OpenCV and MediaPipe.

## Run

Needs Python 3.10+, a webcam, and Tkinter for the desktop UI (`sudo apt install python3-tk` on Debian/Ubuntu).

```bash
./run.sh              # desktop UI
./run.sh --demo       # plain video window, press q to quit
./run.sh --camera 2   # use another camera
```

The first run creates `.venv`, installs the dependencies and downloads the hand model (8 MB), so it needs an internet connection.

## Gestures

| Gesture | Extended fingers |
|---------|------------------|
| Fist | none |
| Point | index |
| Peace | index, middle |
| Rock On | index, middle, ring |
| Stop | all except the thumb |
| Open Hand | all |

In the desktop window, each hand has its own colour, and the diagram beside the video lights up the fingers the app sees as extended.

Any other combination shows as "Unknown". To add a gesture, add its finger pattern to `GESTURES` in `hand_tracking/gesture_recognizer.py`.

## Use from Python

```python
import cv2
from hand_tracking import HandTracker, draw_hands, recognize_gesture

tracker = HandTracker()
camera = cv2.VideoCapture(0)
ok, frame = camera.read()
for hand in tracker.process_frame(frame):   # 21 (x, y) pixel points per hand
    print(recognize_gesture(hand))
```

## Structure

```
hand_tracking/
├── __main__.py             command line and the --demo window
├── desktop_ui.py           Tkinter app
├── hand_tracker.py         model download, camera, detection, drawing
├── gesture_recognizer.py   finger pattern -> gesture name
└── config.py               settings
tests/
```

## Settings and problems

Camera size, number of hands, and detection and finger sensitivity are in `hand_tracking/config.py`.

- **Could not open camera:** close other apps using it, try `--camera 1`, or on Linux add yourself to the `video` group.
- **Hands are missed:** improve the lighting or lower `DETECTION_CONFIDENCE`.

MediaPipe itself sends usage statistics to Google and has no setting to turn that off.

## Tests

```bash
.venv/bin/python -m unittest
```

## License

MIT
