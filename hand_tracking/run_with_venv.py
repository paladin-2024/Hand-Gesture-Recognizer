#!/usr/bin/env python3
"""Run hand tracking app with virtual environment for proper dependency management."""

import subprocess
import sys
import os

def setup_environment():
    """Create and activate virtual environment, install dependencies."""
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    venv_path = os.path.join(script_dir, 'venv')
    requirements_path = os.path.join(script_dir, 'requirements.txt')
    
    print("=" * 60)
    print("Hand Tracking - Virtual Environment Setup")
    print("=" * 60)
    print()
    
    # Create virtual environment if it doesn't exist
    if not os.path.exists(venv_path):
        print("Creating virtual environment...")
        result = subprocess.run([sys.executable, '-m', 'venv', venv_path])
        
    # Check Python executable in venv
    venv_python = os.path.join(venv_path, 'bin', 'python')
    
    # Install dependencies
    print("Installing dependencies from requirements.txt...")
    result = subprocess.run([venv_python, '-m', 'pip', 'install', '-r', requirements_path])
    
    if result.returncode == 0:
        print("✓ Dependencies installed successfully!")
        return venv_python
    else:
        print("✗ Failed to install dependencies")
        print("Please run: pip install -r requirements.txt --break-system-packages")
        return None

def main():
    """Main function."""
    # Setup environment
    python = setup_environment()
    
    if python is None:
        sys.exit(1)
    
    # Run the desktop UI app with venv Python
    print()
    print("=" * 60)
    print("Starting Hand Tracking Desktop UI")
    print("=" * 60)
    print()
    
    import sys
    sys.path.insert(0, '.')
    
    try:
        from hand_tracking.desktop_ui import run_hand_tracking_app
        
        app = run_hand_tracking_app()
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
