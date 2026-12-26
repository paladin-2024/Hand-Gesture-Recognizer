"""Settings for the hand tracking application."""

from pathlib import Path

# MediaPipe hand landmark model, downloaded on first run
MODEL_PATH = Path(__file__).with_name("hand_landmarker.task")
MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/1/hand_landmarker.task"
)

# Camera
CAMERA_INDEX = 0
CAPTURE_WIDTH = 640
CAPTURE_HEIGHT = 480

# Detection
MAX_HANDS = 2
DETECTION_CONFIDENCE = 0.7

# A finger counts as extended when its tip is this many times farther from the
# wrist than its middle joint (for the thumb: from the little finger's base).
# Raise it if curled fingers are counted as extended.
EXTENDED_RATIO = 1.0

# One RGB colour per hand, used for its skeleton and its status display
HAND_COLORS = ((92, 242, 227), (255, 111, 174))
