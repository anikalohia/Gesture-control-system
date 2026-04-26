import cv2

class CameraModule:
    def __init__(self, target_width=640, target_height=480, fps=30):
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        self.cap.set(cv2.CAP_PROP_FPS, fps)
        self.target_width = target_width
        self.target_height = target_height

    def get_frame(self):
        success, frame = self.cap.read()
        if not success:
            return False, None
        
        # Mirror the frame horizontally for selfie-view
        frame = cv2.flip(frame, 1)
        # Downsample for faster processing
        frame_resized = cv2.resize(frame, (self.target_width, self.target_height))
        return True, frame_resized

    def release(self):
        self.cap.release()
