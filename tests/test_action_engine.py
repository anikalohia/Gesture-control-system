import unittest
from unittest.mock import patch
from src.action_engine import ActionEngine

class TestActionEngine(unittest.TestCase):
    def setUp(self):
        self.engine = ActionEngine()

    @patch('pyautogui.click')
    def test_left_click_action(self, mock_click):
        self.engine.execute("Left Click", None)
        mock_click.assert_called_once()

    @patch('pyautogui.rightClick')
    def test_right_click_action(self, mock_right_click):
        self.engine.execute("Right Click", None)
        mock_right_click.assert_called_once()

if __name__ == '__main__':
    unittest.main()
