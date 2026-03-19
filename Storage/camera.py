import cv2
import numpy as np

class Camera:
    def __init__(self, camera_id=0):
        self.Object = cv2.VideoCapture(camera_id=0)
        self.is_working = self.Object.isOpened()

    def Is_Working(self):
        pass

    def get_frames(self):
        if self.Working:
            self.ret, self.frame = self.capture.read()
            return self.ret, self.frame
        if not self.Working:
            placeholder = np.zeros((480, 640, 3), np.uint8)
            placeholder[:,:] = (255, 0, 0)
            self.success, self.placeholder_bytes = cv2.imencode(".jpg", placeholder)

    def cleanup(self):
        pass