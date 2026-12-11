#!/usr/bin/env python3
"""Test script to verify hand tracking module is working."""

import sys


def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")
    
    try:
        from hand_tracking import (
            HandTracker,
            HandLandmark,
            GestureRecognizer,
            HandTrackingApp,
            run_hand_tracking_app
        )
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_config():
    """Test that configuration can be loaded."""
    print("\nTesting configuration...")
    
    try:
        from hand_tracking import config
        print(f"✓ Config loaded successfully")
        print(f"  - Model path: {config.MODEL_PATH}")
        print(f"  - Demo mode: {config.DEMO_MODE}")
        print(f"  - Capture width: {config.CAPTURE_WIDTH}")
        print(f"  - Capture height: {config.CAPTURE_HEIGHT}")
        print(f"  - Output dir: {config.OUTPUT_DIR}")
        print(f"  - Gesture threshold: {config.GESTURE_THRESHOLD}")
        return True
    except Exception as e:
        print(f"✗ Config error: {e}")
        return False


def test_hand_tracker():
    """Test hand tracker initialization."""
    print("\nTesting HandTracker...")
    
    try:
        from hand_tracking import HandTracker
        
        tracker = HandTracker(max_hands=2, detection_confidence=0.7)
        print("✓ HandTracker initialized successfully")
        
        # Check attributes
        if hasattr(tracker, 'process_frame'):
            print("✓ Has process_frame method")
        if hasattr(tracker, 'draw_landmarks'):
            print("✓ Has draw_landmarks method")
        if hasattr(tracker, 'is_hand_detected'):
            print("✓ Has is_hand_detected method")
        
        return True
    except Exception as e:
        print(f"✗ HandTracker error: {e}")
        return False


def test_gesture_recognizer():
    """Test gesture recognizer."""
    print("\nTesting GestureRecognizer...")
    
    try:
        from hand_tracking import GestureRecognizer
        
        recognizer = GestureRecognizer(threshold=1.5)
        print("✓ GestureRecognizer initialized successfully")
        
        # Check gestures are registered
        if hasattr(recognizer, 'gestures'):
            print(f"✓ Has {len(recognizer.gestures)} gesture recognizers:")
            for name in recognizer.gestures.keys():
                print(f"  - {name}")
        
        return True
    except Exception as e:
        print(f"✗ GestureRecognizer error: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("Hand Tracking Module Test Suite")
    print("=" * 60 + "\n")
    
    results = []
    
    results.append(test_imports())
    results.append(test_config())
    results.append(test_hand_tracker())
    results.append(test_gesture_recognizer())
    
    print("\n" + "=" * 60)
    if all(results):
        print("✓ All tests passed!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run demo: python main.py (command line)")
        print("3. Or run GUI: python run_gui.py (desktop window)")
    else:
        print("✗ Some tests failed. Please check errors above.")
    
    return all(results)


if __name__ == "__main__":
    import sys
    success = main()
    sys.exit(0 if success else 1)
