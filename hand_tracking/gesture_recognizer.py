"""Gesture recognition from the 21 MediaPipe hand landmarks."""

import numpy as np

from . import config

WRIST, THUMB_JOINT, THUMB_TIP, PINKY_BASE = 0, 3, 4, 17
# (middle joint, tip) of the index, middle, ring and little fingers
FINGERS = ((6, 8), (10, 12), (14, 16), (18, 20))

# Extended fingers as (thumb, index, middle, ring, little)
GESTURES = {
    (0, 0, 0, 0, 0): "Fist",
    (0, 1, 0, 0, 0): "Point",
    (0, 1, 1, 0, 0): "Peace",
    (0, 1, 1, 1, 0): "Rock On",
    (0, 1, 1, 1, 1): "Stop",
    (1, 1, 1, 1, 1): "Open Hand",
}


def extended_fingers(hand):
    """Return (thumb, index, middle, ring, little) as 0 or 1."""
    def is_extended(origin, joint, tip):
        # Comparing distances keeps this independent of hand size and rotation.
        return int(
            np.linalg.norm(hand[tip] - hand[origin])
            > config.EXTENDED_RATIO * np.linalg.norm(hand[joint] - hand[origin])
        )

    # A folded thumb crosses the palm, so measure it from the little finger's base.
    thumb = is_extended(PINKY_BASE, THUMB_JOINT, THUMB_TIP)
    return (thumb, *(is_extended(WRIST, joint, tip) for joint, tip in FINGERS))


def recognize_gesture(hand):
    """Return the gesture name for a (21, 2) landmark array, or None."""
    return GESTURES.get(extended_fingers(hand))
