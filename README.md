# 🖐️ Gesture Control System

A high-performance, computer vision-based desktop application that enables touchless interaction with your computer. Using a standard webcam, this system translates hand gestures into precise system actions like cursor movement, clicking, scrolling, and more.

![Project Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Python Version](https://img.shields.io/badge/Python-3.10+-blue)
![Framework](https://img.shields.io/badge/Framework-MediaPipe-orange)

---

## ✨ Key Features

- **🚀 Responsive Cursor Control**: Low-latency index finger tracking with exponential moving average (EMA) smoothing.
- **✨ Cursor Sparkles**: An interactive, system-wide particle trail that follows your movements.
- **🖱️ Full Mouse Emulation**: Support for left-click, right-click, and vertical scrolling.
- **⌨️ System Shortcuts**: Switch tabs or take screenshots with simple hand signs.
- **⏯️ Global Toggle**: Instantly enable/disable control using `Alt + G`.
- **📊 Real-time HUD**: Visual feedback overlay showing detected gestures, hand landmarks, and performance metrics (FPS).

---

## 🎮 Recognized Gestures

| Gesture | Fingers Extended | System Action |
| :--- | :--- | :--- |
| **Cursor Move** | Index | Moves the system mouse cursor |
| **Two Finger Click** | Index + Middle | Left Click |
| **Left Click** | Thumb + Index pinch | Left Click (Alternative) |
| **Right Click** | Thumb + Middle pinch | Right Click |
| **Scroll** | Index + Middle + Ring | Scroll Up/Down by moving hand |
| **Swipe** | Open Palm (All fingers) | Switch Tabs (`Ctrl+Tab` / `Ctrl+Shift+Tab`) |
| **Screenshot** | Rock Sign (Index + Pinky) | Saves a PNG screenshot |

---

## 🏗️ System Architecture

The system is built with a modular pipeline for efficiency and maintainability:

1.  **Camera Module**: Captures high-frame-rate video input.
2.  **Hand Detector**: Leverages **MediaPipe** to track 21 hand landmarks in 3D space.
3.  **Gesture Classifier**: Analyzes landmark geometry to identify specific hand states.
4.  **Action Engine**: Map gestures to OS-level events via **PyAutoGUI** with built-in debouncing.
5.  **Overlay Renderer**: Draws the augmented reality HUD for user feedback.
6.  **Cursor Sparkle**: A transparent overlay providing desktop-wide visual flair.

---

## 🛠️ Installation

### Prerequisites
- Python 3.10 or higher
- A standard USB or Integrated Webcam

### Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/gesture-control-system.git
   cd gesture-control-system
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

1.  **Start the application**:
    ```bash
    python main.py
    ```
2.  **Global Hotkey**: Press `Alt + G` to toggle gesture control. When active, your hand movements will control the system.
3.  **Exit**: Press `q` in the video preview window or `Ctrl + C` in the terminal.

### Configuration
Adjust sensitivity and thresholds in `config/default_config.json`:
- `sensitivity`: Cursor speed multiplier.
- `pinch_threshold`: Distance sensitivity for click detection.
- `scroll_speed`: Sensitivity of the scrolling gesture.
- `toggle_hotkey`: Customize the global toggle shortcut.

---

## 🛡️ Troubleshooting

- **Cursor Jitter**: Ensure good lighting and a neutral background.
- **Permission Errors**: On macOS and Windows, ensure the terminal/IDE has **Accessibility Permissions** to control the mouse.
- **Low FPS**: Close background applications or try a lower resolution webcam setting in `src/settings.py`.
