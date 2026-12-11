#!/usr/bin/env python3
"""
Example usage of the Hand Tracking module.
This file demonstrates various ways to use the hand tracking system.
"""

import cv2
from hand_tracking import (
    HandTracker, 
    GestureRecognizer,
    config
)


def basic_hand_detection():
    """Example 1: Basic hand detection and visualization."""
    print("=" * 60)
    print("Example 1: Basic Hand Detection")
    print("=" * 60)
    
    # Initialize tracker
    tracker = HandTracker(max_hands=2, detection_confidence=0.7)
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAPTURE_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAPTURE_HEIGHT)
    
    print("Press 'q' to quit\n")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process frame for hand detection
        results, landmarks = tracker.process_frame(frame)
        
        if results > 0:
            # Draw landmarks on frame
            frame = tracker.draw_landmarks(frame, num_hands=results)
            
            print(f"✓ Detected {results} hand(s)")
        else:
            print("No hand detected in this frame")
        
        cv2.imshow('Hand Detection', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    return tracker


def gesture_recognition_example():
    """Example 2: Gesture recognition."""
    print("\n" + "=" * 60)
    print("Example 2: Gesture Recognition")
    print("=" * 60)
    
    from hand_tracking import HandTracker, GestureRecognizer
    
    tracker = HandTracker()
    recognizer = GestureRecognizer(threshold=1.5)
    
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results, landmarks = tracker.process_frame(frame)
        
        if results > 0 and len(landmarks) > 0:
            # Recognize gesture from first hand
            gesture = recognizer.recognize_gesture(landmarks[0])
            
            print(f"\nGesture detected: {gesture}")
            print("Try making different hand gestures!")
        
        cv2.imshow('Gesture Recognition', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


def multi_hand_tracking():
    """Example 3: Tracking multiple hands."""
    print("\n" + "=" * 60)
    print("Example 3: Multi-Hand Tracking")
    print("=" * 60)
    
    tracker = HandTracker(max_hands=2, detection_confidence=0.7)
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process with max 2 hands
        results, landmarks = tracker.process_frame(frame)
        
        if results > 0:
            frame = tracker.draw_landmarks(frame, num_hands=results, hand_landmarks=landmarks)
            
            print(f"\nTracking {results} hand(s)...")
            
            # Draw numbered boxes for each hand
            for i, lm_set in enumerate(landmarks):
                x, y = int(lm_set[0].x * frame.shape[1]), int(lm_set[0].y * frame.shape[0])
                cv2.putText(frame, f'Hand {i+1}', (x, y),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
        
        cv2.imshow('Multi-Hand Tracking', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


def landmard_position_tracking():
    """Example 4: Track specific landmark positions."""
    print("\n" + "=" * 60)
    print("Example 4: Landmark Position Tracking")
    print("=" * 60)
    
    tracker = HandTracker()
    cap = cv2.VideoCapture(0)
    
    # Key landmarks
    Wrist = 0
    ThumbTip = 4
    MiddleTip = 12
    PinkyTip = 18
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results, landmarks = tracker.process_frame(frame)
        
        if len(landmarks) > 0:
            lm_set = landmarks[0]
            
            # Get positions (normalized x, y coordinates)
            wrist_pos = (lm_set[Wrist].x * frame.shape[1], 
                         lm_set[Wrist].y * frame.shape[0])
            thumb_tip_pos = (lm_set[ThumbTip].x * frame.shape[1],
                             lm_set[ThumbTip].y * frame.shape[0])
            
            # Calculate distance from wrist to thumb tip
            import math
            dx = thumb_tip_pos[0] - wrist_pos[0]
            dy = thumb_tip_pos[1] - wrist_pos[1]
            distance = math.sqrt(dx*dx + dy*dy)
            
            # Draw positions on frame
            cv2.circle(frame, wrist_pos, 5, (0, 255, 0), -1)
            cv2.circle(frame, thumb_tip_pos, 5, (0, 0, 255), -1)
            cv2.putText(frame, 'Wrist', (wrist_pos[0], wrist_pos[1] - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(frame, 'Thumb Tip', (thumb_tip_pos[0], thumb_tip_pos[1] - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            # Draw line between wrist and thumb tip
            cv2.line(frame, wrist_pos, thumb_tip_pos, (255, 0, 0), 2)
            
            print(f"Hand position: ({wrist_pos[0]:.0f}, {wrist_pos[1]:.0f})")
            print(f"Thumb tip position: ({thumb_tip_pos[0]:.0f}, {thumb_tip_pos[1]:.0f})")
            print(f"Distance from wrist: {distance:.0f} pixels")
        
        cv2.imshow('Landmark Tracking', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


def gesture_classification_example():
    """Example 5: Advanced gesture classification."""
    print("\n" + "=" * 60)
    print("Example 5: Gesture Classification")
    print("=" * 60)
    
    from hand_tracking import HandTracker, GestureRecognizer
    
    tracker = HandTracker()
    recognizer = GestureRecognizer(threshold=1.5)
    cap = cv2.VideoCapture(0)
    
    # Available gestures
    gestures = {
        'Fist': 0,
        'Point': 1,
        'V-Sign': 2,
        'Rock On': 3,
        'Stop': 4,
        'Open Hand': 5
    }
    
    gesture_history = []
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results, landmarks = tracker.process_frame(frame)
        
        if len(landmarks) > 0:
            lm_set = landmarks[0]
            gesture = recognizer.recognize_gesture(lm_set)
            
            # Display gesture on frame
            cv2.putText(frame, f'Gesture: {gesture}', (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 3)
            
            print(f"\nCurrent gesture: {gesture}")
            print("Try different gestures to see recognition results!")
            
            # Store gesture history (for analysis)
            gesture_history.append((len(frame), gesture))
        
        cv2.imshow('Gesture Classification', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    # Print summary
    print(f"\n\nRecorded {len(gesture_history)} frames.")


def config_customization():
    """Example 6: Configuring the tracker."""
    print("\n" + "=" * 60)
    print("Example 6: Configuration Options")
    print("=" * 60)
    
    # Create tracker with different settings
    fast_tracker = HandTracker(
        max_hands=2,           # Track up to 2 hands
        detection_confidence=0.5  # Lower threshold = more sensitive
    )
    
    # Custom gesture recognizer
    strict_recognizer = GestureRecognizer(threshold=1.0)  # More sensitive
    
    print("\nCustom tracker settings:")
    print(f"  Max hands: {fast_tracker.hands.max_num_hands}")
    print(f"  Detection confidence: {fast_tracker.hands.min_detection_confidence:.2f}")
    print(f"  Model complexity: {fast_tracker.hands.model_complexity}")
    
    print(f"\nStrict recognizer threshold: {strict_recognizer.threshold}")
    print("\nLower threshold = more sensitive gesture detection!")


def main():
    """Run all examples."""
    print("\nHand Tracking Module - Example Usage\n")
    
    # Run through examples
    basic_hand_detection()
    
    print("\n\nTo run other examples, uncomment their calls in this file.")
    print("\nOr copy any example function and run it directly:")
    print("  gesture_recognition_example()")
    print("  multi_hand_tracking()")
    print("  landmark_position_tracking()")
    print("  gesture_classification_example()")


if __name__ == "__main__":
    main()
