# Hand Gesture Recognizer 🖐️

A comprehensive computer vision application for real-time hand movement detection and gesture recognition using **OpenCV** and **MediaPipe**.

![Hand Tracking](https://img.shields.io/badge/OpenCV-4.8+-blue)
![Python Version](https://img.shields.io/badge/python-3.8%2B-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## 🚀 Quick Start

### Installation

```bash
cd /home/nzabanita/projects/opencv/hand_tracking
pip install -r requirements.txt
```

### Run the Application

**Option 1: Desktop Window (Recommended)**
```bash
python easy_start.py
```

**Option 2: Terminal Demo**
```bash
python main.py
```

Press 'q' to quit either demo.

## ✨ Features

- 🎯 **Real-time Hand Detection**: Tracks up to 2 hands simultaneously using MediaPipe Hands model
- 🖐️ **Gesture Recognition**: Recognizes multiple gestures (Open hand, Peace sign, Rock on, Stop, Pointing)
- 📹 **Visual Landmarks**: Displays MediaPipe's 21-point hand skeleton with color-coded connections
- 💻 **Desktop UI**: Full-featured Tkinter desktop application with controls and status display
- 📊 **Event Logging**: Real-time event log with timestamps
- ⚡ **FPS Monitoring**: Performance metrics displayed in real-time

## 🎮 Supported Gestures

| Gesture | Description | Fingers Extended |
|---------|-------------|------------------|
| **Fist** | All fingers curled inward | 0 |
| **Point** | Index finger only | 1 |
| **V-Sign** | Index + Middle fingers | 2 |
| **Rock On** | Index + Middle + Ring | 3 |
| **Stop** | All except thumb | 4 |
| **Open Hand** | All fingers extended | 5 |

## 📁 Project Structure

```
opencv/
├── README.md                      # This file
├── requirements.txt               # Core dependencies
└── hand_tracking/
    ├── config.py                  # Configuration settings
    ├── desktop_ui.py             # Desktop GUI application
    ├── easy_start.py             # Simple launcher with auto-checks
    ├── example_usage.py          # Usage examples
    ├── gesture_recognizer.py     # Gesture recognition logic
    ├── GESTURES.md               # Gesture documentation
    ├── hand_tracker.py           # Hand detection class
    ├── INSTALL.md                # Installation guide
    ├── main.py                   # Terminal demo script
    ├── PUSH_GUIDE.md             # Git workflow guide
    ├── README.md                 # Module documentation
    ├── requirements_gui.txt      # GUI dependencies
    ├── run_gui.py                # GUI launcher
    ├── start.sh                  # Shell startup script
    ├── SUMMARY.md                # Project summary
    ├── test_hand_tracking.py     # Test suite
    ├── CHANGELOG.md              # Version history
    └── __init__.py               # Module exports
```

## 🛠️ Technical Stack

- **OpenCV**: Computer vision and video processing
- **MediaPipe Hands**: Robust hand tracking with landmark detection
- **Tkinter**: Desktop GUI framework
- **NumPy**: Numerical operations
- **Pillow**: Image processing

## 🔧 Configuration

Edit `hand_tracking/config.py` to customize:

```python
# Camera settings
CAPTURE_WIDTH = 640
CAPTURE_HEIGHT = 480

# Detection sensitivity
GESTURE_THRESHOLD = 1.5

# Output settings  
OUTPUT_DIR = "data"
OUTPUT_VIDEO_FORMAT = "mp4"
```

## 📖 Documentation

- **[README.md](hand_tracking/README.md)** - Main usage guide
- **[INSTALL.md](hand_tracking/INSTALL.md)** - Installation instructions
- **[GESTURES.md](hand_tracking/GESTURES.md)** - Gesture recognition details  
- **[SUMMARY.md](hand_tracking/SUMMARY.md)** - Project overview
- **[CHANGELOG.md](hand_tracking/CHANGELOG.md)** - Version history

## 🧪 Testing

```bash
python test_hand_tracking.py
```

Runs comprehensive tests on all modules.

## 📦 Dependencies

See `requirements.txt` and `hand_tracking/requirements_gui.txt`.

Core dependencies:
- opencv-python>=4.8.0
- numpy>=1.24.0
- mediapipe>=0.10.0
- Pillow>=9.0.0
- imutils>=2.5.0

## 📝 License

MIT License - Feel free to use and modify!

## 🔄 Git Workflow

For progressive commits and pushing to GitHub:

See **[PUSH_GUIDE.md](hand_tracking/PUSH_GUIDE.md)** for detailed Git workflow instructions.

Repository URL: `https://github.com/paladin-2024/Hand-Gesture-Recognizer.git`

## 🚀 Use Cases

Perfect for:
- Sign language recognition projects
- Gesture-controlled interfaces
- Accessibility tools
- Human-computer interaction research
- Educational computer vision labs

---

**Built with ❤️ using OpenCV and MediaPipe**
