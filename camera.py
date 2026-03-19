import cv2
import numpy as np

class Camera:
    # Initialize
    def __init__(self, src):
        self.capture = cv2.VideoCapture(src)
        self.works = self.capture.isOpened()

    # Read the Camera    
    def read(self):
        if not self.works:
            return None
        ret, frame = self.capture.read()
        if not ret:
            return None
        return frame

    # Release after using
    def release(self):
        if self.works:
            self.capture.release()

    # Encode the Frame
    def encode(self, frame):
        success, buffer = cv2.imencode(".jpg", frame)
        if not success:
            return None
        frame_bytes = buffer.tobytes()
        print(f"frame to bytes completed, Length: {len(frame_bytes)} bytes")
        return frame_bytes

    # Create a placeholder
    def create_placeholder(self, height=480, width=640):
        placeholder = np.zeros((height, width, 3), np.uint8)
        placeholder[:,:] = (255, 0, 0)
        _, buffer = cv2.imencode(".jpg", placeholder)
        return buffer.tobytes()