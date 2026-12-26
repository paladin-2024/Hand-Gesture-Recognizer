# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Webcam hand tracking and gesture recognition in Python: OpenCV capture, MediaPipe HandLandmarker, Tkinter desktop UI.

## Commands

Run from the repository root.

```bash
./run.sh [--demo] [--camera N]              # creates .venv, installs, starts the app
.venv/bin/python -m hand_tracking --demo    # start without the install step
.venv/bin/python -m unittest                # all tests
.venv/bin/python -m unittest tests.test_gestures.GestureTest.test_unlisted_finger_pattern_is_none
```

There is no linter, build step or CI.

## Architecture

Each frame goes through the same steps in both front ends (`desktop_ui.py` and `run_demo` in `__main__.py`): `HandTracker.process_frame` -> `draw_hands` -> `recognize_gesture`. Keep detection and gesture logic out of the front ends.

- A "hand" is always a (21, 2) numpy array of pixel coordinates in MediaPipe's landmark order.
- `recognize_gesture` reduces a hand to a (thumb, index, middle, ring, little) 0/1 tuple and looks it up in `GESTURES`.
- `HandLandmarker` runs in VIDEO mode, which requires strictly increasing timestamps; `process_frame` handles that. Use a new `HandTracker` for unrelated images.
- The desktop UI does everything on the Tk thread through `root.after`, because Tk widgets are not thread-safe.
- The model file (`hand_tracking/hand_landmarker.task`) is gitignored and downloaded by `ensure_model`. The tracker test that needs it is skipped when it is missing.

## Dependencies

- `mp.solutions` no longer exists in current MediaPipe; use `mediapipe.tasks`. Most online examples use the old API.
- MediaPipe depends on `opencv-contrib-python`. Don't add `opencv-python`: both install the same `cv2` files.
- `HandTracker.close()` sends MediaPipe usage statistics to Google, with no option to disable it, and can block for about 20 s on a bad connection. That is why `main()` ends with `os._exit`, and why the tests are sometimes slow.
