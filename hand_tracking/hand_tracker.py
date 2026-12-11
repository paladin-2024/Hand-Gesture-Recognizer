"""Hand Tracker using MediaPipe Hands."""

import cv2
import mediapipe as mp
from dataclasses import dataclass

@dataclass
class HandLandmark:
    """Represents a hand landmark point."""
    x: float
    y: float
    z: float
    
    @property
    def position(self) -> tuple[float, float]:
        return (self.x, self.y)


class HandTracker:
    """Tracks hands and extracts landmarks from video frames."""
    
    def __init__(self, max_hands=2, detection_confidence=0.7):
        """
        Initialize hand tracker.
        
        Args:
            max_hands: Maximum number of hands to track (default 2)
            detection_confidence: Confidence threshold for hand detection (default 0.7)
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            model_complexity=0,  # Use fast mode
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.hand_detected = False
    
    def process_frame(self, frame) -> tuple[int, list[HandLandmark]]:
        """
        Process a video frame to detect and track hands.
        
        Args:
            frame: OpenCV BGR frame
            
        Returns:
            Tuple of (number of hands detected, list of hand landmarks for each hand)
        """
        # Flip the frame horizontally for MediaPipe processing
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        height, width = rgb_frame.shape[:2]
        
        results = self.hands.process(rgb_frame)
        
        if results.multi_hand_landmarks is None:
            return (0, [])
        
        self.hand_detected = True
        
        hands_landmarks = []
        for landmark_set in results.multi_hand_landmarks:
            landmarks = []
            # Extract all 21 hand landmarks
            for i in range(self.mp_hands.HOLANDMARKS_COUNT):
                landmark = landmark_set.landmark[i]
                x, y = (
                    int(landmark.x * width),
                    int(landmark.y * height)
                )
                z = int(landmark.z * width) if landmark.z else 0
                landmarks.append(HandLandmark(x, y, z))
            hands_landmarks.append(landmarks)
        
        return (len(results.multi_hand_landmarks), hands_landmarks)
    
    def draw_landmarks(self, frame, num_hands: int = None, hand_landmarks: list = None) -> cv2.ndarray:
        """
        Draw hand landmarks and connections on the frame.
        
        Args:
            frame: OpenCV BGR frame
            num_hands: Number of hands to draw (optional)
            hand_landmarks: List of hand landmark sets (optional)
            
        Returns:
            Modified frame with landmarks drawn
        """
        if num_hands is None:
            num_hands = len(self.hands.landmark_set.multi_hand_landmarks) if self.hands else 0
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        for i, landmark_set in enumerate(self.hands.landmark_set.multi_hand_landmarks[:num_hands]):
            # Draw connections between landmarks
            self.mp_draw.draw_landmarks(
                frame, 
                landmark_set, 
                self.mp_hands.HAND_CONNECTIONS,
                landmarker_color=self.mp_draw.DrawingSpec(color=(255, 0, 0), thickness=2)
            )
            
            # Draw palm box with background
            landmarks = landmark_set.landmark
            
            # Connect wrist to center of palm
            self.mp_draw.draw_line(
                frame, 
                [landmarks[0], landmarks[9]], 
                color=(255, 0, 0), 
                width=3
            )
            
            # Draw hand index finger
            self.mp_draw.draw_line(
                frame, 
                [landmarks[8], landmarks[12]], 
                color=(0, 255, 0), 
                width=2
            )
            
            # Draw thumb line
            self.mp_draw.draw_line(
                frame, 
                [landmarks[4], landmarks[3]], 
                color=(0, 255, 255), 
                width=1
            )
        
        return frame
    
    def is_hand_detected(self) -> bool:
        """Check if a hand has been detected."""
        return self.hand_detected
    
    def get_landmarks(self) -> list[HandLandmark]:
        """Get all detected hand landmarks."""
        # This would need to be called from the process_frame result
        return []

