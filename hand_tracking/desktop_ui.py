"""Tkinter desktop application."""

import time
import tkinter as tk

import cv2
from PIL import Image, ImageTk

from . import config
from .gesture_recognizer import extended_fingers, recognize_gesture
from .hand_tracker import draw_hands, open_camera

GROUND = "#15112e"
PANEL = "#1f1a42"
LINE = "#4a4385"
TEXT = "#eceaff"
MUTED = "#aaa4d6"
ACCENT = "#%02x%02x%02x" % config.HAND_COLORS[0]

BODY = ("Noto Sans", 11)
HEADING = ("Nimbus Sans Narrow", 26, "bold")

# Base, folded tip and extended tip of each finger in the hand diagram, thumb first
FINGER_LINES = (
    ((36, 88), (42, 78), (14, 62)),
    ((42, 62), (41, 52), (36, 22)),
    ((56, 58), (56, 48), (55, 12)),
    ((70, 60), (71, 50), (74, 18)),
    ((83, 67), (85, 58), (92, 34)),
)


class HandStatus(tk.Frame):
    """Diagram of one hand's extended fingers, with its gesture name."""

    def __init__(self, parent, color):
        super().__init__(parent, bg=PANEL)
        self.color = color
        self.diagram = tk.Canvas(self, width=108, height=132, bg=PANEL, highlightthickness=0)
        self.diagram.pack(side=tk.LEFT, padx=(14, 8), pady=12)
        self.palm = self.diagram.create_polygon(
            48, 78, 79, 80, 75, 110, 56, 110, width=18, joinstyle=tk.ROUND)
        self.fingers = [
            self.diagram.create_line(*base, *folded, width=11, capstyle=tk.ROUND)
            for base, folded, _ in FINGER_LINES
        ]
        self.name = tk.Label(self, bg=PANEL, font=HEADING, anchor="w")
        self.name.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.show(None)

    def show(self, hand):
        """Update from a landmark array, or None when there is no hand."""
        extended = (0,) * 5 if hand is None else extended_fingers(hand)
        palm = LINE if hand is None else self.color
        self.diagram.itemconfig(self.palm, fill=palm, outline=palm)
        for item, is_extended, (base, folded, tip) in zip(self.fingers, extended, FINGER_LINES):
            self.diagram.coords(item, *base, *(tip if is_extended else folded))
            self.diagram.itemconfig(item, fill=self.color if is_extended else LINE)
        if hand is None:
            self.name.config(text="No hand", fg=MUTED)
        else:
            self.name.config(text=recognize_gesture(hand) or "Unknown", fg=self.color)


class HandTrackingApp:
    """Window with the camera view, a status display per hand and an event log."""

    def __init__(self, tracker, camera_index):
        self.tracker = tracker
        self.camera_index = camera_index
        self.camera = None
        self.last_status = None
        self.last_time = 0.0

        self.root = tk.Tk()
        self.root.title("Hand Movement Tracker")
        self.root.configure(bg=GROUND)
        self.root.geometry("1120x680")
        self.root.minsize(860, 560)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.fps_text = tk.StringVar()
        self._build_ui()

    def _build_ui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.view = tk.Canvas(self.root, bg=GROUND, highlightthickness=0)
        self.view.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.view.bind("<Configure>", lambda event: self.camera or self._show_idle())

        side = tk.Frame(self.root, bg=GROUND, width=310)
        side.grid(row=0, column=1, sticky="ns", padx=(0, 20), pady=20)
        side.pack_propagate(False)

        self.hand_views = []
        for i in range(config.MAX_HANDS):
            color = "#%02x%02x%02x" % config.HAND_COLORS[i % len(config.HAND_COLORS)]
            hand_view = HandStatus(side, color)
            hand_view.pack(fill=tk.X, pady=(0, 10))
            self.hand_views.append(hand_view)

        self.button = tk.Button(
            side, text="Start tracking", command=self.start, font=(*BODY, "bold"),
            bg=ACCENT, fg=GROUND, activebackground=TEXT, activeforeground=GROUND,
            relief=tk.FLAT, borderwidth=0, pady=10, cursor="hand2",
            highlightthickness=2, highlightbackground=GROUND, highlightcolor=TEXT)
        self.button.pack(side=tk.BOTTOM, fill=tk.X)
        self.button.bind("<Return>", lambda event: self.button.invoke())
        self.button.focus_set()
        tk.Label(side, textvariable=self.fps_text, bg=GROUND, fg=MUTED, font=BODY,
                 anchor="w").pack(side=tk.BOTTOM, fill=tk.X, pady=(6, 10))

        self.log_text = tk.Text(
            side, height=4, width=1, bg=GROUND, fg=MUTED, font=BODY, wrap=tk.WORD,
            relief=tk.FLAT, borderwidth=0, highlightthickness=0, spacing3=4,
            state=tk.DISABLED)
        self.log_text.bind("<Configure>", lambda event: self.log_text.see(tk.END))
        self.log_text.pack(fill=tk.BOTH, expand=True, pady=(8, 0))

    def _draw_corners(self, width, height):
        """Mark the corners of a centred area of this size."""
        center_x, center_y = self.view.winfo_width() / 2, self.view.winfo_height() / 2
        for sx in (-1, 1):
            for sy in (-1, 1):
                x = center_x + sx * (width / 2 - 2)
                y = center_y + sy * (height / 2 - 2)
                self.view.create_line(
                    x - sx * 34, y, x, y, x, y - sy * 34, fill=ACCENT, width=3)

    def _show_idle(self):
        width, height = self.view.winfo_width(), self.view.winfo_height()
        self.view.delete("all")
        self._draw_corners(width, height)
        self.view.create_text(
            width / 2, height / 2, text="Start tracking,\nthen hold up a hand",
            fill=TEXT, font=HEADING, width=width - 80, justify="center")

    def _show_frame(self, frame):
        area_width, area_height = self.view.winfo_width(), self.view.winfo_height()
        scale = min(area_width / frame.shape[1], area_height / frame.shape[0])
        width = max(1, int(frame.shape[1] * scale))
        height = max(1, int(frame.shape[0] * scale))
        image = cv2.cvtColor(cv2.resize(frame, (width, height)), cv2.COLOR_BGR2RGB)
        self.photo = ImageTk.PhotoImage(Image.fromarray(image))
        self.view.delete("all")
        self.view.create_image(area_width / 2, area_height / 2, image=self.photo)
        self._draw_corners(width, height)

    def start(self):
        try:
            self.camera = open_camera(self.camera_index)
        except RuntimeError as e:
            self.log(f"{e}. Close other apps using it, then try again.")
            return
        self.button.config(text="Stop tracking", command=self.stop, bg=PANEL, fg=TEXT)
        self.log("Tracking started")
        self.last_time = time.monotonic()
        self._update()

    def stop(self):
        if self.camera is None:
            return
        self.camera.release()
        self.camera = None
        self.root.after_cancel(self.next_update)
        self._show_idle()
        for hand_view in self.hand_views:
            hand_view.show(None)
        self.button.config(text="Start tracking", command=self.start, bg=ACCENT, fg=GROUND)
        self.fps_text.set("")
        self.last_status = None
        self.log("Tracking stopped")

    def _update(self):
        # shortcut: capture runs on the UI thread, move it to a worker thread
        # and queue if a slow camera makes the window lag
        self.next_update = self.root.after(1, self._update)
        ok, frame = self.camera.read()
        if not ok:
            self.log("The camera stopped sending frames. Check that it is connected.")
            self.stop()
            return

        hands = self.tracker.process_frame(frame)
        draw_hands(frame, hands)
        self._show_frame(frame)
        for i, hand_view in enumerate(self.hand_views):
            hand_view.show(hands[i] if i < len(hands) else None)

        status = ", ".join(recognize_gesture(hand) or "Unknown" for hand in hands)
        if status != self.last_status:
            self.log(status or "No hand in view")
            self.last_status = status

        now = time.monotonic()
        self.fps_text.set(f"{1 / max(now - self.last_time, 0.001):.0f} frames per second")
        self.last_time = now

    def log(self, message):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"{time.strftime('%H:%M:%S')}  {message}\n")
        self.log_text.config(state=tk.DISABLED)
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
