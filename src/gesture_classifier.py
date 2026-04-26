import math

class GestureClassifier:
    def __init__(self, pinch_threshold=0.05): # Normalized threshold
        self.pinch_threshold = pinch_threshold

    def is_finger_extended(self, landmarks, tip_id, pip_id):
        # Finger is extended if tip y-coordinate < pip y-coordinate (inverted axis on screen)
        return landmarks[tip_id].y < landmarks[pip_id].y

    def get_pinch_distance(self, landmarks, id1, id2):
        x1, y1 = landmarks[id1].x, landmarks[id1].y
        x2, y2 = landmarks[id2].x, landmarks[id2].y
        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    def classify(self, landmarks, prev_landmarks=None):
        if not landmarks or len(landmarks) < 21:
            return "None", None

        # Finger states
        index_extended = self.is_finger_extended(landmarks, 8, 6)
        middle_extended = self.is_finger_extended(landmarks, 12, 10)
        ring_extended = self.is_finger_extended(landmarks, 16, 14)
        pinky_extended = self.is_finger_extended(landmarks, 20, 18)

        # Distances
        index_thumb_dist = self.get_pinch_distance(landmarks, 8, 4)
        middle_thumb_dist = self.get_pinch_distance(landmarks, 12, 4)

        # Classify Click Gestures first
        if index_thumb_dist < self.pinch_threshold:
            return "Left Click", None
        elif middle_thumb_dist < self.pinch_threshold:
            return "Right Click", None

        # Screenshot (Rock Sign: Index and Pinky extended)
        if index_extended and pinky_extended and not middle_extended and not ring_extended:
            return "Screenshot", None

        # Scroll (Three fingers: Index, Middle, and Ring extended)
        if index_extended and middle_extended and ring_extended and not pinky_extended:
            if prev_landmarks:
                dy = landmarks[8].y - prev_landmarks[8].y
                if dy > 0.007:
                    return "Scroll Down", dy
                elif dy < -0.007:
                    return "Scroll Up", dy
            return "Scroll Hold", None
        
        # Click (Two fingers: Index and Middle extended)
        elif index_extended and middle_extended and not ring_extended and not pinky_extended:
            return "Two Finger Click", None
        
        elif index_extended and not middle_extended and not ring_extended and not pinky_extended:
            return "Cursor Move", None

        # Tab Switching (Open Palm swipe)
        if index_extended and middle_extended and ring_extended and pinky_extended:
            if prev_landmarks:
                dx = landmarks[0].x - prev_landmarks[0].x # Wrist movement
                if dx > 0.02: # Thresholds may need tuning
                    return "Tab Right", None
                elif dx < -0.02:
                    return "Tab Left", None
            return "Open Palm", None

        return "None", None
