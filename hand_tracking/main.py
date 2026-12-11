#!/usr/bin/env python3
"""Main script to run hand tracking application."""

import cv2
import sys
import time


def main():
    """Run the hand tracking demo application."""
    
    print("=" * 60)
    print("Hand Movement Tracker - OpenCV & MediaPipe")
    print("=" * 60)
    
    # Check dependencies
    try:
        import mediapipe as mp
        from PIL import Image
    except ImportError as e:
        print(f"Error: Missing required dependency: {e}")
        print("Please install dependencies with:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    
    # Initialize MediaPipe Hand Landmarker
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        model_complexity=0
    )
    mp_draw = mp.solutions.drawing_utils
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam. Please check camera permissions.")
        sys.exit(1)
    
    # Set optimal camera properties
    cap.set(cv2.CAP_PROP_FPS, 30)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    print("\nCamera opened successfully!")
    print("Starting hand tracking...")
    print("Press 'q' to quit\n" + "=" * 60 + "\n")
    
    start_time = time.time()
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("\nFailed to receive frame. Exiting.")
            break
        
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image_num = int(cv2.time(0)) + frame_count
        
        results = hands.process(rgb_frame)
        
        if results.multi_hand_landmarks:
            print(f"Hand detected! Frame {frame_count}")
            
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks on the frame
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )
                
                # Draw background box around hand
                landmark = hand_landmarks.landmark
                
                thumb_tip = landmark[4]
                middle_tip = landmark[12]
                wrist = landmark[0]
                
                x_coords = [int(thumb_tip.x), int(wrist.x)]
                y_coords = [int(thumb_tip.y), int(wrist.y)]
                
                # Draw rectangle around hand
                cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), 
                             (0, 255, 0), 2)
        
        # Display FPS counter
        fps = 1.0 / (time.time() - start_time) if frame_count > 0 else 0
        frame_count += 1
        
        cv2.putText(frame, f'FPS: {fps:.1f}', (10, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Show the frame
        cv2.imshow('Hand Tracking - Press q to quit', frame)
        
        # Keyboard control
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nQuit command received. Stopping...")
            break
    
    # Release resources
    cap.release()
    hands.close()
    cv2.destroyAllWindows()
    
    print(f"\nTotal frames processed: {frame_count}")
    print("Hand tracking demo completed successfully!")


if __name__ == "__main__":
    main()
