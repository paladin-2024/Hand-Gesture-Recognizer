# Changelog

All notable changes to the Hand Tracking module will be documented in this file.

## [2.0.0] - 2026-12-26

### Changed
- Rebuilt around one tracker (`hand_tracker.py`) and one gesture recognizer
  (`gesture_recognizer.py`), shared by the desktop UI and the demo.
- Moved from MediaPipe's removed `solutions` API to `HandLandmarker`. The model is
  downloaded on first run.
- One entry point, `python -m hand_tracking`, and one launcher, `run.sh`.
- `HandTracker.process_frame` returns a list of (21, 2) pixel arrays, and
  `recognize_gesture(hand)` replaces the `GestureRecognizer` class.
- New desktop look: glowing skeletons in one colour per hand, and a live diagram of
  which fingers are extended.
- `config.py` settings now apply to the whole application.

### Removed
- The other launchers and install scripts, `example_usage.py`, `imutils`, and the
  documentation that repeated the README.

## [1.0.0] - 2026-12-12

### Initial Release

#### Added
- **Hand Detection Module** (`hand_tracker.py`)
  - Real-time hand detection using MediaPipe Hands model
  - Support for tracking up to 2 hands simultaneously
  - Landmark visualization with MediaPipe drawing tools
  - Configurable detection confidence and max hands
  
- **Gesture Recognition** (`gesture_recognizer.py`)
  - Gesture classification based on finger positions
  - Supports gestures: Open hand, Peace sign, Stop, Rock on, Pointing, Fist
  - Distance-based threshold for gesture detection
  
- **Desktop UI Application** (`desktop_ui.py`)
  - Tkinter-based desktop window application
  - Camera feed display with real-time tracking
  - Gesture recognition status panel
  - Event log with timestamps
  - Start/Stop controls
  - Detection confidence display

- **Terminal Demo** (`main.py`)
  - Command-line interface for hand tracking demo
  - FPS monitoring
  - Real-time landmark visualization
  - Press 'q' to quit

#### Features
- Real-time video processing at 30 FPS (configurable)
- MediaPipe Hands model integration for robust detection
- Color-coded landmark connections:
  - Green: Wrist to palm center
  - Orange: Index finger trajectory
  - Yellow: Thumb position
- Configurable parameters in `config.py`:
  - Capture width/height
  - Gesture threshold
  - Output directory and format
  - Video recording settings

#### Supported Gestures
- Open Hand (5 fingers)
- Peace Sign / V-sign (2 fingers)
- Rock On (3 fingers)
- Stop / High Five (4 fingers)
- Pointing (index finger only)
- Fist (0 fingers)

#### Documentation
- README.md: Main usage guide with examples
- INSTALL.md: Installation and troubleshooting
- GESTURES.md: Gesture recognition details
- SUMMARY.md: Project summary and quick start
- example_usage.py: Usage examples and demos
- test_hand_tracking.py: Module testing suite

#### Configuration Files
- `requirements.txt`: Core dependencies
- `requirements_gui.txt`: Complete GUI dependencies
- `config.py`: Application configuration settings

#### Launchers
- `run_gui.py`: Python launcher for desktop UI
- `start.sh`: Shell script launcher
- `easy_start.py`: Auto-check launcher
- `__main__.py`: CLI entry point

#### Testing
- Comprehensive test suite in `test_hand_tracking.py`
- Tests module imports, configuration, and initialization

---

## Future Enhancements (TODO)

### Planned Features
- [ ] Video recording capability with MediaPipe model files
- [ ] Gesture command mapping (e.g., peace sign = play music)
- [ ] Multi-hand gesture interaction detection
- [ ] Landmark trajectory tracking over time
- [ ] Web UI version using Flask/FastAPI
- [ ] Mobile app support (Android/iOS)
- [ ] Cloud integration for remote gesture recognition
- [ ] Pre-trained gesture datasets
- [ ] Custom gesture training interface

### Performance Improvements
- [ ] Multi-threaded processing for higher FPS
- [ ] GPU acceleration support
- [ ] Model optimization for embedded devices

### Advanced Features
- [ ] Hand pose estimation beyond landmarks
- [ ] Hand shape classification (grasping, waving)
- [ ] Eye-hand coordination tracking
- [ ] Depth-aware hand tracking (if depth camera available)
- [ ] Gesture-to-text transcription

---

## Version Numbering

Follows [Semantic Versioning](https://semver.org/):
- MAJOR.Minor.PATCH
- Breaking changes → increment MAJOR
- New features → increment MINOR  
- Bug fixes → increment PATCH

---

**Built with ❤️ using OpenCV and MediaPipe**
