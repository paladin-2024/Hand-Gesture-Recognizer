#!/usr/bin/env python3
"""Command-line entry point for hand tracking application."""

import sys


def main():
    """Main entry point."""
    print("=" * 60)
    print("Hand Movement Tracker")
    print("OpenCV + MediaPipe Hands Computer Vision App")
    print("=" * 60)
    print()
    print("Available commands:")
    print()
    print("  python main.py              # Run terminal demo")
    print("  python run_gui.py           # Open desktop UI window")
    print("  python test_hand_tracking.py # Run module tests")
    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
