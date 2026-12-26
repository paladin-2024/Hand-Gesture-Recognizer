"""Entry point: python -m hand_tracking [--demo] [--camera N]"""

import argparse
import os
import sys
import time

import cv2

from . import config
from .gesture_recognizer import recognize_gesture
from .hand_tracker import HandTracker, draw_hands, open_camera


def run_demo(tracker, camera_index):
    """Show the camera in a plain OpenCV window until q is pressed."""
    camera = open_camera(camera_index)
    print("Press q in the video window to quit.")
    last_time = time.monotonic()
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                raise RuntimeError("The camera stopped sending frames")
            hands = tracker.process_frame(frame)
            draw_hands(frame, hands)
            for hand in hands:
                x, y = hand[0].astype(int).tolist()
                cv2.putText(frame, recognize_gesture(hand) or "Unknown", (x, y),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            now = time.monotonic()
            cv2.putText(frame, f"FPS: {1 / max(now - last_time, 0.001):.0f}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            last_time = now
            cv2.imshow("Hand Tracking - press q to quit", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                return
    finally:
        camera.release()
        cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(prog="hand_tracking", description="Webcam hand tracking")
    parser.add_argument("--demo", action="store_true",
                        help="plain OpenCV window instead of the desktop UI")
    parser.add_argument("--camera", type=int, default=config.CAMERA_INDEX,
                        help="camera number (default: %(default)s)")
    args = parser.parse_args()

    status = 0
    try:
        tracker = HandTracker()
        if args.demo:
            run_demo(tracker, args.camera)
        else:
            # Imported here so the demo works without Tkinter.
            from .desktop_ui import HandTrackingApp
            HandTrackingApp(tracker, args.camera).run()
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        status = 1
    except KeyboardInterrupt:
        pass
    # Closing the tracker sends MediaPipe usage statistics and can hang for 20 s
    # on a bad connection. The camera is already released, so end the process here.
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(status)


if __name__ == "__main__":
    main()
