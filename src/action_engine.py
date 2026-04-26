import pyautogui
import time

class ActionEngine:
    def __init__(self, sensitivity=1.5, scroll_speed=3, sparkle=None):
        self.sensitivity = sensitivity
        self.scroll_speed = scroll_speed
        self.sparkle = sparkle
        
        pyautogui.FAILSAFE = False
        self.screen_w, self.screen_h = pyautogui.size()
        
        self.prev_x, self.prev_y = 0, 0
        self.alpha = 0.5 # Smoothing factor
        
        self.last_click_time = 0
        self.click_debounce = 0.5
        
        self.last_scroll_time = 0
        self.scroll_debounce = 0.08

        self.last_tab_time = 0
        self.tab_debounce = 1.0

        self.last_screenshot_time = 0
        self.screenshot_debounce = 2.0

    def execute(self, gesture, landmarks, movement_data=None):
        current_time = time.time()

        if gesture == "Cursor Move" and landmarks:
            # Map normalized coordinates to screen
            target_x = int(landmarks[8].x * self.screen_w * self.sensitivity)
            target_y = int(landmarks[8].y * self.screen_h * self.sensitivity)
            
            # Constrain to screen bounds
            target_x = max(0, min(self.screen_w - 1, target_x))
            target_y = max(0, min(self.screen_h - 1, target_y))

            # Smoothing
            smoothed_x = self.alpha * target_x + (1 - self.alpha) * self.prev_x
            smoothed_y = self.alpha * target_y + (1 - self.alpha) * self.prev_y
            
            pyautogui.moveTo(smoothed_x, smoothed_y, _pause=False)
            
            if self.sparkle:
                self.sparkle.emit(smoothed_x, smoothed_y)
            
            self.prev_x, self.prev_y = smoothed_x, smoothed_y

        elif gesture in ["Left Click", "Two Finger Click"]:
            if current_time - self.last_click_time > self.click_debounce:
                pyautogui.click()
                self.last_click_time = current_time

        elif gesture == "Right Click":
            if current_time - self.last_click_time > self.click_debounce:
                pyautogui.rightClick()
                self.last_click_time = current_time

        elif gesture == "Screenshot":
            if current_time - self.last_screenshot_time > self.screenshot_debounce:
                timestamp = time.strftime("%Y%m%d-%H%M%S")
                pyautogui.screenshot(f'screenshot_{timestamp}.png')
                print(f"Screenshot saved: screenshot_{timestamp}.png")
                self.last_screenshot_time = current_time

        elif gesture in ["Scroll Up", "Scroll Down"]:
            if current_time - self.last_scroll_time > self.scroll_debounce:
                direction = 1 if gesture == "Scroll Up" else -1
                scroll_amount = int(direction * self.scroll_speed * 100) # scale
                pyautogui.scroll(scroll_amount)
                self.last_scroll_time = current_time
        
        elif gesture == "Tab Right":
             if current_time - self.last_tab_time > self.tab_debounce:
                 pyautogui.hotkey('ctrl', 'tab')
                 self.last_tab_time = current_time
                 
        elif gesture == "Tab Left":
             if current_time - self.last_tab_time > self.tab_debounce:
                 pyautogui.hotkey('ctrl', 'shift', 'tab')
                 self.last_tab_time = current_time
