import unittest
from src.gesture_classifier import GestureClassifier

class DummyLandmark:
    def __init__(self, x, y, z=0):
        self.x = x
        self.y = y
        self.z = z

class TestGestureClassifier(unittest.TestCase):
    def setUp(self):
        self.classifier = GestureClassifier(pinch_threshold=0.05)

    def test_left_click(self):
        landmarks = [DummyLandmark(0, 0)] * 21
        landmarks[8] = DummyLandmark(0.5, 0.5) # Index tip
        landmarks[4] = DummyLandmark(0.51, 0.51) # Thumb tip (close enough to pinch)
        
        # Extend all other fingers to avoid misclassification
        landmarks[6] = DummyLandmark(0.5, 0.6) # Index PIP
        landmarks[12] = DummyLandmark(0.7, 0.5) # Middle tip
        landmarks[10] = DummyLandmark(0.7, 0.6)
        landmarks[16] = DummyLandmark(0.8, 0.5) # Ring tip
        landmarks[14] = DummyLandmark(0.8, 0.6)
        landmarks[20] = DummyLandmark(0.9, 0.5) # Pinky tip
        landmarks[18] = DummyLandmark(0.9, 0.6)

        gesture, _ = self.classifier.classify(landmarks)
        self.assertEqual(gesture, "Left Click")

if __name__ == '__main__':
    unittest.main()
