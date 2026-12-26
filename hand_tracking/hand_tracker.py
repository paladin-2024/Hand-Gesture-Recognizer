"""Hand detection with MediaPipe, plus the camera and drawing helpers."""

import http.client
import os
import time
import urllib.request

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks.python import BaseOptions, vision

from . import config


def ensure_model():
    """Download the hand model if it is not there yet."""
    if config.MODEL_PATH.exists():
        return
    print(f"Downloading hand model to {config.MODEL_PATH} ...")
    # Rename only once complete, so an interrupted download is never used.
    part = config.MODEL_PATH.with_name(config.MODEL_PATH.name + ".part")
    try:
        with urllib.request.urlopen(config.MODEL_URL, timeout=30) as response:
            data = response.read()
        part.write_bytes(data)
        os.replace(part, config.MODEL_PATH)
    except (OSError, http.client.HTTPException) as e:
        raise RuntimeError(
            f"Could not download the hand model: {e}\n"
            f"Check your connection, or download {config.MODEL_URL}\n"
            f"yourself and save it as {config.MODEL_PATH}"
        ) from e


def open_camera(index):
    """Open a webcam at the configured size."""
    camera = cv2.VideoCapture(index)
    if not camera.isOpened():
        camera.release()
        raise RuntimeError(f"Could not open camera {index}")
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAPTURE_WIDTH)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAPTURE_HEIGHT)
    return camera


class HandTracker:
    """Finds hands in consecutive video frames."""

    def __init__(self, max_hands=config.MAX_HANDS,
                 detection_confidence=config.DETECTION_CONFIDENCE):
        ensure_model()
        self._landmarker = vision.HandLandmarker.create_from_options(
            vision.HandLandmarkerOptions(
                base_options=BaseOptions(model_asset_path=str(config.MODEL_PATH)),
                running_mode=vision.RunningMode.VIDEO,
                num_hands=max_hands,
                min_hand_detection_confidence=detection_confidence,
            )
        )
        self._last_ms = -1

    def process_frame(self, frame):
        """Return one (21, 2) array of pixel coordinates per hand in a BGR frame."""
        height, width = frame.shape[:2]
        image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB),
        )
        # MediaPipe rejects timestamps that do not increase.
        self._last_ms = max(self._last_ms + 1, int(time.monotonic() * 1000))
        result = self._landmarker.detect_for_video(image, self._last_ms)
        return [
            np.array([(point.x * width, point.y * height) for point in hand])
            for hand in result.hand_landmarks
        ]

    def close(self):
        self._landmarker.close()


def draw_hands(frame, hands):
    """Draw each hand's skeleton onto the frame as glowing lines in its own colour."""
    if not hands:
        return
    glow = frame.copy()
    for image, width in ((glow, 12), (frame, 2)):
        if image is frame:
            cv2.addWeighted(glow, 0.35, frame, 0.65, 0, dst=frame)
        for i, hand in enumerate(hands):
            color = config.HAND_COLORS[i % len(config.HAND_COLORS)][::-1]  # BGR
            points = [(int(x), int(y)) for x, y in hand]
            for line in vision.HandLandmarksConnections.HAND_CONNECTIONS:
                cv2.line(image, points[line.start], points[line.end], color, width, cv2.LINE_AA)
            for point in points:
                cv2.circle(image, point, width + 1, color, -1, cv2.LINE_AA)
