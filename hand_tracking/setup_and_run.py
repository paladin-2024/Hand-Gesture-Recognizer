#!/usr/bin/env python3
"""Setup and run hand tracking application."""

import subprocess
import sys
import os

def install_dependencies():
    """Install all required dependencies."""
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    requirements_path = os.path.join(script_dir, 'requirements_gui.txt')
    
    print("=" * 60)
    print("Installing Hand Tracking Dependencies")
    print("=" * 60)
    print()
    
    try:
        result = subprocess.run([
            sys.executable, '-m', 'pip', 'install', 
            '--break-system-packages',
            '-r', requirements_path,
            '-q'  # Quiet mode
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ Dependencies installed successfully!")
            print()
            print("Available packages:")
            for line in result.stdout.split('\n'):
                if 'Successfully' in line:
                    print(f"  {line.strip()}")
            
            return True
        else:
            print("Warning: Some packages may already be installed.")
            print("Proceeding with application launch...")
            return False
            
    except Exception as e:
        print(f"Error installing dependencies: {e}")
        return False

def run_app():
    """Run the hand tracking desktop UI."""
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    try:
        from hand_tracking.desktop_ui import run_hand_tracking_app
        
        print()
        print("=" * 60)
        print("Hand Tracking Desktop Application")
        print("=" * 60)
        print()
        
        app = run_hand_tracking_app()
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Please ensure all dependencies are installed.")
        return False
        
    except Exception as e:
        print(f"\nApplication error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

def main():
    """Main function."""
    print("=" * 60)
    print("Hand Gesture Recognizer Setup")
    print("=" * 60)
    print()
    
    # Install dependencies
    install_dependencies()
    print()
    
    # Run application
    success = run_app()
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
