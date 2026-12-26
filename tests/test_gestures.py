import unittest

import numpy as np

from hand_tracking.gesture_recognizer import GESTURES, recognize_gesture


def make_hand(fingers):
    """Build an upright hand, wrist at the bottom, with the given fingers extended."""
    hand = np.zeros((21, 2))
    hand[0] = (100, 200)
    hand[1:4] = (70, 180), (50, 160), (40, 140)
    hand[4] = (20, 120) if fingers[0] else (90, 140)
    for i, extended in enumerate(fingers[1:]):
        x, first = 70 + 20 * i, 5 + 4 * i
        ys = (110, 80, 60, 40) if extended else (110, 80, 100, 120)
        hand[first:first + 4] = [(x, y) for y in ys]
    return hand


class GestureTest(unittest.TestCase):
    def test_every_gesture_at_any_size_and_rotation(self):
        for fingers, name in GESTURES.items():
            for angle in (0, 90, 200):
                for scale in (0.3, 3):
                    with self.subTest(name=name, angle=angle, scale=scale):
                        c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
                        hand = make_hand(fingers) @ np.array([[c, -s], [s, c]]) * scale
                        self.assertEqual(recognize_gesture(hand), name)

    def test_unlisted_finger_pattern_is_none(self):
        self.assertIsNone(recognize_gesture(make_hand((0, 0, 0, 0, 1))))


if __name__ == "__main__":
    unittest.main()
