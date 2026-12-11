"""Desktop UI Application for Hand Tracking."""

import cv2
import mediapipe as mp
import numpy as np
import tkinter as tk
from tkinter import ttk, scrolledtext
from PIL import Image, ImageTk


class HandTrackingApp:
    """Desktop application for hand movement tracking and visualization."""
    
    def __init__(self):
        """Initialize the desktop application."""
        self.root = tk.Tk()
        self.root.title("Hand Movement Tracker")
        self.root.geometry("1280x720")
        
        # MediaPipe initialization
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            model_complexity=0
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # Setup UI components
        self._setup_ui()
        
    def _setup_ui(self):
        """Setup the user interface components."""
        # Main frame with split layout
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Video display on the left (larger)
        video_frame = ttk.LabelFrame(main_frame, text="Camera View", padding=5)
        video_frame.grid(row=0, column=0, sticky='nes', padx=(5, 2), pady=(5, 10))
        
        # Status information panel on the right
        status_frame = ttk.LabelFrame(main_frame, text="Status Panel", padding=5)
        status_frame.grid(row=0, column=1, sticky='nsew', padx=(5, 5), pady=(5, 10))
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        # Video display area
        self.video_label = ttk.Label(video_frame, text="Initializing camera...")
        self.video_label.pack(expand=True, fill='both')
        
        # Status variables and labels
        self.status_vars = {
            'hand_detected': tk.BooleanVar(value=False),
            'gesture': tk.StringVar(value="No gesture"),
            'confidence': tk.StringVar(value="--"),
            'frame_rate': tk.StringVar(value="--")
        }
        
        # Create status display widgets
        self._create_status_widgets(status_frame)
        
        # Control buttons
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=1, column=0, sticky='ew', padx=5, pady=(10, 5))
        
        buttons_frame = ttk.Frame(control_frame)
        buttons_frame.pack()
        
        start_btn = ttk.Button(
            buttons_frame,
            text="Start Tracking",
            command=self.start_tracking
        )
        start_btn.pack(side=tk.LEFT, padx=2)
        
        stop_btn = ttk.Button(
            buttons_frame,
            text="Stop Tracking",
            command=self.stop_tracking
        )
        stop_btn.pack(side=tk.LEFT, padx=2)
        
        # Camera controls
        cam_settings_frame = ttk.LabelFrame(main_frame, text="Camera Settings", padding=5)
        cam_settings_frame.grid(row=1, column=1, sticky='ew', padx=5, pady=(0, 5))
        
        self.camera_label = ttk.Label(cam_settings_frame, text="Webcam 0")
        self.camera_label.pack(anchor=tk.W)
        
        # Log panel at bottom
        log_frame = ttk.LabelFrame(main_frame, text="Event Log", padding=5)
        log_frame.grid(row=2, column=0, columnspan=2, sticky='ew', padx=5, pady=(5, 5))
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=6)
        self.log_text.pack(fill='both', expand=True)
        
    def _create_status_widgets(self, parent):
        """Create status display widgets."""
        # Hand detected label
        ttk.Label(parent, text="Hand Detected:").pack(anchor=tk.W)
        self.hand_detected_label = ttk.Label(
            parent,
            text="False",
            foreground='red'
        )
        self.hand_detected_label.pack(anchor=tk.W)
        
        # Gesture detection display
        ttk.Label(parent, text="Gesture:").pack(anchor=tk.W)
        self.gesture_label = ttk.Label(parent, textvariable=self.status_vars['gesture'])
        self.gesture_label.pack(anchor=tk.W)
        
        # Confidence level
        ttk.Label(parent, text="Detection Confidence:").pack(anchor=tk.W)
        self.confidence_label = ttk.Label(
            parent,
            textvariable=self.status_vars['confidence']
        )
        self.confidence_label.pack(anchor=tk.W)
    
    def start_tracking(self):
        """Start camera tracking."""
        self.video_label.config(text="Starting camera...")
        
        # Try to open webcam
        self.camera = cv2.VideoCapture(0)
        if not self.camera.isOpened():
            self.video_label.config(text="Error: Could not open camera!")
            return
        
        # Set optimal frame rate
        self.camera.set(cv2.CAP_PROP_FPS, 30)
        
        self.is_running = True
        
        # Start tracking loop in a thread
        import threading
        self.thread = threading.Thread(target=self._tracking_loop, daemon=True)
        self.thread.start()
        
    def stop_tracking(self):
        """Stop camera tracking."""
        self.is_running = False
        if self.camera:
            self.release_camera()
    
    def release_camera(self):
        """Release camera resources."""
        if self.camera:
            self.camera.release()
            self.camera = None
    
    def _tracking_loop(self):
        """Main tracking loop (runs in background thread)."""
        while self.is_running:
            ret, frame = self.camera.read()
            if not ret:
                continue
            
            # Process frame for hand detection
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb_frame)
            
            # Draw results on frame
            modified_frame = frame.copy()
            
            if results.multi_hand_landmarks:
                for landmark_set in results.multi_hand_landmarks:
                    self.mp_draw.draw_landmarks(
                        modified_frame,
                        landmark_set,
                        self.mp_hands.HAND_CONNECTIONS
                    )
                    
                    # Update UI with latest detection
                    num_hands = len(results.multi_hand_landmarks)
                    hand_detected = num_hands > 0
                    
                    if hand_detected:
                        for i, landmarks in enumerate(results.multi_hand_landmarks):
                            self._update_ui(landmarks[0], i + 1)
            else:
                hand_detected = False
            
            # Convert to BGR and display
            bgr_frame = cv2.cvtColor(modified_frame, cv2.COLOR_RGB2BGR)
            
            # Display in tkinter window
            if self.camera:
                img = Image.fromarray(bgr_frame)
                photo = ImageTk.PhotoImage(img)
                
                self.photo_img = photo  # Keep reference
                self.video_label.config(image=photo)
                
            # Sleep briefly to avoid CPU overload
            cv2.waitKey(1)
        
    def _update_ui(self, landmark: dict, hand_num: int):
        """Update UI with current detection state."""
        # Update hand detected label
        self.hand_detected_label.config(text="True", foreground='green')
        self.status_vars['hand_detected'].set(True)
        
        # Get landmarks
        lm = landmark.landmark
        
        # Check for gestures
        gesture = self._recognize_gesture(lm)
        self.status_vars['gesture'].set(f"Gesture {hand_num}: {gesture}")
    
    def _recognize_gesture(self, landmark) -> str:
        """Recognize gesture from landmarks."""
        lm = landmark.landmark
        
        # Simple gesture detection based on finger positions
        fingers_up = 0
        
        # Thumb (base=8, tip=4)
        thumb_tip = lm[4] if lm[4].visibility > 0.5 else None
        thumb_base = lm[8] if lm[8].visibility > 0.5 else None
        if thumb_tip and thumb_base:
            if self._finger_extended(thumb_base, thumb_tip):
                fingers_up += 1
        
        # Index (base=6, tip=10)
        index_tip = lm[10] if lm[10].visibility > 0.5 else None
        index_base = lm[6] if lm[6].visibility > 0.5 else None
        if index_tip and index_base:
            if self._finger_extended(index_base, index_tip):
                fingers_up += 1
        
        # Middle (base=12, tip=14)
        middle_tip = lm[14] if lm[14].visibility > 0.5 else None
        middle_base = lm[12] if lm[12].visibility > 0.5 else None
        if middle_tip and middle_base:
            if self._finger_extended(middle_base, middle_tip):
                fingers_up += 1
        
        # Ring (base=16, tip=18)
        ring_tip = lm[18] if lm[18].visibility > 0.5 else None
        ring_base = lm[16] if lm[16].visibility > 0.5 else None
        if ring_tip and ring_base:
            if self._finger_extended(ring_base, ring_tip):
                fingers_up += 1
        
        # Little (base=20, tip=22) - Note: landmark 22 doesn't exist, use 20 as base and 22 would be tip
        little_tip = lm[22] if hasattr(lm, '__len__') and len(lm) > 21 else None
        little_base = lm[20] if lm[20].visibility > 0.5 else None
        if little_tip:
            if self._finger_extended(little_base, little_tip):
                fingers_up += 1
        
        # Map finger count to gestures
        if fingers_up == 0:
            return "Fist"
        elif fingers_up == 2:
            # Check which fingers are extended
            index_extended = lm[10].visibility > 0.5 and self._finger_extended(lm[6], lm[10])
            middle_extended = lm[14].visibility > 0.5 and self._finger_extended(lm[12], lm[14])
            if index_extended and middle_extended:
                return "Peace Sign"
            else:
                return f"V-sign ({fingers_up} fingers)"
        elif fingers_up == 3:
            return "Rock On"
        elif fingers_up == 4:
            return "Stop / High Five"
        elif fingers_up == 5:
            return "Open Hand"
        
        return f"Fingers up: {fingers_up}"
    
    def _finger_extended(self, base, tip):
        """Check if finger is extended."""
        if not base or not tip:
            return False
        
        # Calculate Euclidean distance
        dx = tip.x - base.x
        dy = tip.y - base.y
        distance = np.sqrt(dx*dx + dy*dy)
        
        return distance > 0.2
    
    def log(self, message):
        """Add message to event log."""
        timestamp = tk.DateTime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
    
    def run(self):
        """Run the application."""
        # Initial log messages
        self.log("Hand Tracking Application Started")
        self.log("Loading MediaPipe models...")
        
        try:
            self.root.mainloop()
        except Exception as e:
            self.log(f"Error: {str(e)}")
    
    def close(self):
        """Close the application."""
        self.stop_tracking()
        self.root.destroy()


def run_hand_tracking_app():
    """Main function to run the hand tracking desktop application."""
    app = HandTrackingApp()
    app.run()
    return app

