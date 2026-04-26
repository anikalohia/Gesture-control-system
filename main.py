import cv2
import time
import keyboard
import threading
from src.camera_module import CameraModule
from src.hand_detector import HandDetector
from src.gesture_classifier import GestureClassifier
from src.action_engine import ActionEngine
from src.overlay_renderer import OverlayRenderer
from src.settings import SettingsManager
from src.cursor_sparkle import CursorSparkle

class GestureControlApp:
    def __init__(self):
        self.settings = SettingsManager()
        self.camera = CameraModule()
        self.detector = HandDetector()
        self.classifier = GestureClassifier(pinch_threshold=0.05)
        self.sparkle = CursorSparkle()
        self.action_engine = ActionEngine(
            sensitivity=self.settings.get("sensitivity", 1.5),
            scroll_speed=self.settings.get("scroll_speed", 3),
            sparkle=self.sparkle
        )
        self.renderer = OverlayRenderer()
        
        self.is_active = True
        self.running = True
        self.prev_landmarks = None

        # Setup hotkey
        toggle_hotkey = self.settings.get("toggle_hotkey", "alt+g")
        keyboard.add_hotkey(toggle_hotkey, self.toggle_active)

    def toggle_active(self):
        self.is_active = not self.is_active
        print(f"Gesture Control {'Resumed' if self.is_active else 'Paused'}")

    def run(self):
        print("Starting Gesture Control System...")
        print("Press 'q' in the camera window or Ctrl+C in terminal to exit.")
        print(f"Press '{self.settings.get('toggle_hotkey')}' to pause/resume.")
        
        try:
            while self.running:
                success, frame = self.camera.get_frame()
                if not success:
                    print("Failed to grab frame")
                    break

                # Process Frame
                landmarks, results = self.detector.process_frame(frame)
                
                gesture = "None"
                movement_data = None
                
                if landmarks and self.is_active:
                    gesture, movement_data = self.classifier.classify(landmarks, self.prev_landmarks)
                    self.action_engine.execute(gesture, landmarks, movement_data)
                    self.prev_landmarks = landmarks
                elif not landmarks:
                    self.prev_landmarks = None

                # Render Overlay
                frame = self.renderer.draw(frame, results, gesture, self.is_active)
                
                cv2.imshow("Gesture Control HUD", frame)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    self.running = False
                    
        except KeyboardInterrupt:
            print("Interrupted by user")
        finally:
            self.sparkle.stop()
            self.camera.release()
            cv2.destroyAllWindows()

if __name__ == "__main__":
    app = GestureControlApp()
    app.run()
