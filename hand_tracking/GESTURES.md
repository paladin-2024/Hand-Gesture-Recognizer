# Gesture Recognition Documentation

## Supported Gestures

The hand tracking system recognizes the following gestures based on hand landmark analysis:

### Basic Finger Counting

| Fingers Extended | Gesture Name    | Description                          |
|------------------|------------------|--------------------------------------|
| 0                | Fist             | All fingers curled inward           |
| 1                | Point            | Index finger extended only          |
| 2                | V-Sign / Peace   | Index + Middle fingers extended     |
| 3                | Rock On          | Index + Middle + Ring extended      |
| 4                | Stop             | All except thumb extended           |
| 5                | Open Hand        | All fingers fully extended          |

### Gesture Recognition Algorithm

The system uses MediaPipe hand landmarks (21 points per hand):

- **Thumb**: Landmarks 4, 8 (tip to base)
- **Index finger**: Landmarks 6, 10
- **Middle finger**: Landmarks 8, 12
- **Ring finger**: Landmarks 16, 20
- **Little finger**: Landmarks 18, 22

### Distance-Based Detection

Each finger is checked by calculating the Euclidean distance between:
- **Knuckle joint** (middle segment)
- **Fingertip** (tip joint)

If distance > threshold (default: 0.2 normalized coordinates), finger is considered extended.

### Gesture Recognition Process

```python
from hand_tracking.gesture_recognizer import GestureRecognizer

# Initialize recognizer with sensitivity threshold
recognizer = GestureRecognizer(threshold=1.5)

# Recognize gesture from landmarks
landmarks = get_hand_landmarks()  # Your source of landmarks
gesture = recognizer.recognize_gesture(landmarks)
print(f"Detected: {gesture}")
```

### Custom Gesture Detection

You can add custom gesture recognition by checking specific landmark combinations:

```python
from hand_tracking import HandTracker

# Track hands
tracker = HandTracker()

while True:
    results, landmarks = tracker.process_frame(frame)
    
    if len(landmarks) > 0:
        # Get first hand's landmarks
        lm = landmarks[0]
        
        # Example: Detect "thumbs up" gesture
        thumb_base = lm[4] if lm[4].visibility > 0.5 else None
        wrist = lm[0] if lm[0].visibility > 0.5 else None
        
        if thumb_base and wrist:
            thumb_extended = np.linalg.norm(
                np.array([thumb_base.x - wrist.x, 
                         thumb_base.y - wrist.y])
            ) > 0.2
            
            # Thumbs up when only thumb is extended
            if thumb_extended:
                print("Thumbs Up Gesture Detected!")
```

## Visual Feedback

The application provides visual feedback through:

- **Green line**: Wrist to palm center
- **Orange line**: Index finger trajectory  
- **Yellow line**: Thumb position

This helps visualize hand orientation and gesture formation.

## Accuracy Tips

1. **Proper Lighting**: Ensure good lighting on your hands
2. **Distance from Camera**: Keep hands 30-50cm from camera
3. **Hand Position**: Keep hands within camera's field of view
4. **Background**: Use contrasting background for better detection
5. **Camera Angle**: Front-facing cameras work best

## Performance Considerations

- Single-threaded processing (can be optimized)
- Uses model_complexity=0 for fastest performance
- FPS typically 20-30 depending on hardware
