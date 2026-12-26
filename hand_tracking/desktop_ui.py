"""Tkinter desktop application."""

import time
import tkinter as tk
from tkinter import scrolledtext, ttk

import cv2
from PIL import Image, ImageTk

from .gesture_recognizer import recognize_gesture
from .hand_tracker import draw_hands, open_camera


class HandTrackingApp:
    """Window with the camera view, detection status and an event log."""

    def __init__(self, tracker, camera_index):
        self.tracker = tracker
        self.camera_index = camera_index
        self.camera = None
        self.last_status = None
        self.last_time = 0.0

        self.root = tk.Tk()
        self.root.title("Hand Movement Tracker")
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.hands_text = tk.StringVar(value="0")
        self.gesture_text = tk.StringVar(value="--")
        self.fps_text = tk.StringVar(value="--")
        self._build_ui()

    def _build_ui(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill=tk.BOTH, expand=True)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(0, weight=1)

        view = ttk.LabelFrame(main, text="Camera View", padding=5)
        view.grid(row=0, column=0, sticky="nsew")
        self.video = ttk.Label(view, text="Press Start Tracking", anchor="center")
        self.video.pack(fill=tk.BOTH, expand=True)

        status = ttk.LabelFrame(main, text="Status", padding=10)
        status.grid(row=0, column=1, sticky="ns", padx=(10, 0))
        for row, (name, text) in enumerate((
            ("Hands:", self.hands_text),
            ("Gesture:", self.gesture_text),
            ("FPS:", self.fps_text),
        )):
            ttk.Label(status, text=name).grid(row=row, column=0, sticky="w")
            ttk.Label(status, textvariable=text, width=22).grid(row=row, column=1, padx=5)

        buttons = ttk.Frame(main)
        buttons.grid(row=1, column=0, columnspan=2, pady=10)
        self.start_button = ttk.Button(buttons, text="Start Tracking", command=self.start)
        self.start_button.pack(side=tk.LEFT, padx=5)
        self.stop_button = ttk.Button(
            buttons, text="Stop Tracking", command=self.stop, state="disabled")
        self.stop_button.pack(side=tk.LEFT, padx=5)

        self.log_text = scrolledtext.ScrolledText(main, height=6)
        self.log_text.grid(row=2, column=0, columnspan=2, sticky="ew")

    def start(self):
        try:
            self.camera = open_camera(self.camera_index)
        except RuntimeError as e:
            self.log(f"Error: {e}")
            return
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        self.log("Tracking started")
        self.last_time = time.monotonic()
        self._update()

    def stop(self):
        if self.camera is None:
            return
        self.camera.release()
        self.camera = None
        self.root.after_cancel(self.next_update)
        self.photo = None
        self.video.config(image="", text="Press Start Tracking")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.hands_text.set("0")
        self.gesture_text.set("--")
        self.fps_text.set("--")
        self.last_status = None
        self.log("Tracking stopped")

    def _update(self):
        # shortcut: capture runs on the UI thread, move it to a worker thread
        # and queue if a slow camera makes the window lag
        self.next_update = self.root.after(1, self._update)
        ok, frame = self.camera.read()
        if not ok:
            self.log("Error: the camera stopped sending frames")
            self.stop()
            return

        hands = self.tracker.process_frame(frame)
        draw_hands(frame, hands)
        self.photo = ImageTk.PhotoImage(
            Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
        self.video.config(image=self.photo)

        status = ", ".join(recognize_gesture(hand) or "Unknown" for hand in hands) or "--"
        self.hands_text.set(str(len(hands)))
        self.gesture_text.set(status)
        if status != self.last_status:
            self.log(f"Gesture: {status}" if hands else "No hand in view")
            self.last_status = status

        now = time.monotonic()
        self.fps_text.set(f"{1 / max(now - self.last_time, 0.001):.0f}")
        self.last_time = now

    def log(self, message):
        self.log_text.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {message}\n")
        self.log_text.see(tk.END)

    def close(self):
        self.stop()
        self.root.destroy()

    def run(self):
        try:
            self.root.mainloop()
        finally:
            if self.camera is not None:
                self.camera.release()
