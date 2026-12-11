#!/usr/bin/env python3
"""
Simple launcher script for the hand tracking desktop UI application.
Run this to start the GUI with a single command.
"""

import sys
from hand_tracking.desktop_ui import run_hand_tracking_app

def main():
    """Start the hand tracking application."""
    print("Starting Hand Movement Tracker Desktop UI...")
    print("Make sure your camera is accessible and permissions are granted.")
    print("Press any key or use the Stop button in the GUI to quit.\n")
    
    try:
        app = run_hand_tracking_app()
        return 0
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user. Exiting...")
        return 0
    except Exception as e:
        print(f"\nError starting application: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
