import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

from hand_tracking import HandTracker, config, draw_hands
from hand_tracking.hand_tracker import ensure_model


class ModelDownloadTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "model.task"
        patch = mock.patch.object(config, "MODEL_PATH", self.path)
        patch.start()
        self.addCleanup(patch.stop)

    def test_saves_model(self):
        with mock.patch("urllib.request.urlopen", return_value=io.BytesIO(b"model")):
            ensure_model()
        self.assertEqual(self.path.read_bytes(), b"model")

    def test_failure_leaves_no_model(self):
        with mock.patch("urllib.request.urlopen", side_effect=OSError("offline")):
            with self.assertRaisesRegex(RuntimeError, "offline"):
                ensure_model()
        self.assertFalse(self.path.exists())


class TrackerTest(unittest.TestCase):
    def test_draw_hands_changes_frame(self):
        frame = np.zeros((100, 100, 3), np.uint8)
        draw_hands(frame, [np.full((21, 2), 50.0)])
        self.assertTrue(frame.any())

    @unittest.skipUnless(config.MODEL_PATH.exists(), "model not downloaded yet")
    def test_blank_frames_have_no_hands(self):
        tracker = HandTracker()
        self.addCleanup(tracker.close)
        frame = np.zeros((480, 640, 3), np.uint8)
        for _ in range(3):
            self.assertEqual(tracker.process_frame(frame), [])


if __name__ == "__main__":
    unittest.main()
