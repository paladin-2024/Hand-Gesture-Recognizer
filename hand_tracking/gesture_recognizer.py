"""Gesture Recognition based on hand landmarks."""

from typing import Callable, Dict, List, Optional, Tuple
import cv2
import numpy as np


class GestureRecognizer:
    """Recognizes gestures from hand landmarks."""
    
    # Hand landmark indices used for gesture detection
    MIDDLE_FINGER_KNuckle = 9  # Index of middle knuckle
    INDEX_FINGER_KNuckle = 6   # Index finger knuckle
    LITTLE_FINGER_KNuckle = 12  # Little finger knuckle
    
    def __init__(self, threshold: float = 1.5):
        """
        Initialize gesture recognizer.
        
        Args:
            threshold: Minimum distance threshold for gesture detection
        """
        self.threshold = threshold
        
        # Common gestures and their definitions
        self.gestures: Dict[str, Callable[[np.ndarray], bool]] = {
            'open_hand': lambda landmarks: self._check_open_hand(landmarks),
            'peace': lambda landmarks: self._check_peace_sign(landmarks),
            'stop': lambda landmarks: self._check_stop_gesture(landmarks),
            'point': lambda landmarks: self._check_pointing(landmarks),
        }
        
    def recognize_gesture(self, landmarks: np.ndarray) -> Optional[str]:
        """
        Recognize gesture from hand landmarks.
        
        Args:
            landmarks: Array of 21 hand landmark points
            
        Returns:
            Name of recognized gesture or None if no gesture detected
        """
        # Check each defined gesture
        for gesture_name, check_fn in self.gestures.items():
            if check_fn(landmarks):
                return gesture_name
        
        return None
    
    def _check_open_hand(self, landmarks: np.ndarray) -> bool:
        """Check if hand is open (palm facing forward)."""
        # Check that fingers are extended and not touching
        finger_count = 0
        finger_names = ['thumb', 'index', 'middle', 'ring', 'little']
        
        for i, knuckle_idx in enumerate([4, 8, 12, 16]):
            # Check if finger is extended (not curled)
            tips = [9, 10, 14, 15, 17]
            middle_knuckles = [3, 7, 11, 13]
            
            if landmarks[landmarks[knuckle_idx].x] != landmarks[landmarks[tips[i]].x]:
                # Check distance from knuckle to tip
                k_pos = np.array([
                    landmarks[knuckle_idx].x,
                    landmarks[knuckle_idx].y
                ])
                
                t_pos = np.array([
                    landmarks[tips[i]].x,
                    landmarks[tips[i]].y
                ])
                
                distance = np.linalg.norm(t_pos - k_pos)
                
                if distance > self.threshold:
                    finger_count += 1
        
        # Open hand has at least 3 extended fingers
        return finger_count >= 3
    
    def _check_peace_sign(self, landmarks: np.ndarray) -> bool:
        """Check for peace sign (index and middle fingers extended)."""
        # Check index and middle fingers are extended
        index_extended = self._is_finger_extended(landmarks, 6, 9)
        middle_extended = self._is_finger_extended(landmarks, 12, 14)
        
        # Other fingers should be curled
        thumb_curlled = self._is_finger_curlled(landmarks, 0, 4)
        ring_curlled = self._is_finger_curlled(landmarks, 16, 20)
        little_curlled = self._is_finger_curlled(landmarks, 8, 9)
        
        return index_extended and middle_extended and thumb_curlled and ring_curlled and little_curlled
    
    def _check_stop_gesture(self, landmarks: np.ndarray) -> bool:
        """Check for stop gesture (all fingers extended)."""
        # Check all fingers are extended
        fingers = [
            self._is_finger_extended(landmarks, 4, 8),   # Thumb
            self._is_finger_extended(landmarks, 6, 10),  # Index
            self._is_finger_extended(landmarks, 8, 12),  # Middle
            self._is_finger_extended(landmarks, 12, 16), # Ring
            self._is_finger_extended(landmarks, 16, 20)  # Little
        ]
        
        return all(fingers)
    
    def _check_pointing(self, landmarks: np.ndarray) -> bool:
        """Check if hand is pointing with index finger."""
        index_extended = self._is_finger_extended(landmarks, 6, 10)
        
        # Thumb should be curled
        thumb_curlled = self._is_finger_curlled(landmarks, 0, 4)
        
        return index_extended and thumb_curlled
    
    def _is_finger_extended(self, landmarks: np.ndarray, base_idx: int, tip_idx: int) -> bool:
        """Check if a finger is extended."""
        # Calculate distance from knuckle to tip
        k_pos = np.array([landmarks[base_idx].x, landmarks[base_idx].y])
        t_pos = np.array([landmarks[tip_idx].x, landmarks[tip_idx].y])
        
        distance = np.linalg.norm(t_pos - k_pos)
        return distance > self.threshold
    
    def _is_finger_curlled(self, landmarks: np.ndarray, base_idx: int, tip_idx: int) -> bool:
        """Check if a finger is curled (not extended)."""
        # Calculate distance from knuckle to tip
        k_pos = np.array([landmarks[base_idx].x, landmarks[base_idx].y])
        t_pos = np.array([landmarks[tip_idx].x, landmarks[tip_idx].y])
        
        distance = np.linalg.norm(t_pos - k_pos)
        return distance <= self.threshold

