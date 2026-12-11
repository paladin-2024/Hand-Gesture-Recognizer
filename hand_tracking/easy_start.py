#!/usr/bin/env python3
"""
Easy start script - checks dependencies and launches hand tracking app.
Simply run: python easy_start.py
"""

import subprocess
import sys


def check_installation():
    """Check if required packages are installed."""
    packages = [
        'opencv-python',
        'numpy', 
        'mediapipe',
        'Pillow'
    ]
    
    missing = []
    for pkg in packages:
        try:
            __import__(pkg.replace('-', '_'))
        except ImportError:
            missing.append(pkg)
    
    if missing:
        print("Missing dependencies:")
        for pkg in missing:
            print(f"  - {pkg}")
        print()
        print("Installing...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--break-system-packages'] + missing)
        print("✓ Installation complete!")
    
    return True


def main():
    """Main function to start the hand tracking app."""
    print("=" * 60)
    print("Hand Tracking Desktop Application")
    print("=" * 60)
    print()
    
    # Check/install dependencies
    check_installation()
    
    print()
    print("Starting Hand Tracking Desktop UI...")
    print("Press the Stop button or use the Close (X) to exit.")
    print()
    
    # Import and run the GUI app
    from hand_tracking.desktop_ui import run_hand_tracking_app
    
    try:
        app = run_hand_tracking_app()
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
