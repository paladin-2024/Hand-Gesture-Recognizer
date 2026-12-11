"""Configuration for hand tracking application."""

# MediaPipe Hand Landmark model
MODEL_PATH = "hand_landmarker.task"
DEMO_MODE = False  # Set True to save videos with landmarks

# Video capture settings
CAPTURE_WIDTH = 640
CAPTURE_HEIGHT = 480

# Output settings
OUTPUT_DIR = "data"
OUTPUT_VIDEO_FORMAT = "mp4"

# Gesture recognition settings
GESTURE_THRESHOLD = 1.5  # Distance threshold in pixels for gesture detection

