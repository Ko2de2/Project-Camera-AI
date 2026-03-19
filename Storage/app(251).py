# http://127.0.0.1:5000/video_feed
# http://127.0.0.1:5000
# python app.py

import cv2
import numpy as np
from flask import Flask, Response, render_template

app = Flask(__name__)

class Camera:
    # Initialize
    def __init__(self, src):
        self.captures = cv2.VideoCapture(src)
        self.works = self.captures.isOpened()

    # Read the Camera    
    def read(self):
        if not self.works:
            return None
        ret, frame = self.captures.read()
        if not ret:
            return None
        return frame

    # Release after using
    def release(self):
        if self.works:

            self.captures.release()

def encode(frame):
    success, buffer = cv2.imencode(".jpg", frame)
    if not success:
        return None
    frame_bytes = buffer.tobytes()
    print(f"frame to bytes completed, Length: {len(frame_bytes)} bytes")
    return frame_bytes

def placeholder(height=480, width=640):
    placeholder = np.zeros((height, width, 3), np.uint8)
    placeholder[:,:] = (255, 0, 0)
    success, placeholder_bytes = cv2.imencode(".jpg", placeholder)

    if not success:
        return None
    
    Alt_bytes = placeholder_bytes.tobytes()
    return Alt_bytes

def Send_Video(frame_bytes, Alt_bytes):
    try:
        if frame_bytes == None:
            frame_bytes = Alt_bytes                       
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    
    except Exception as e:
        print(f"An error has occured : {e}")

@app.route('/video_feed')
def video_feed():
    return Response(Send_Video(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)

# To change form from raw string byte string into unasigned 8 bit integer numpy
            #decoded_buffer = np.frombuffer(byte_string, np.uint8)
            #decoded_frame = cv2.imdecode(decoded_buffer, cv2.IMREAD_COLOR)
# To exit when key "q" is pressed
            #if cv2.waitKey(1) & 0xFF == ord('q'):
                #capture.release()
                #cv2.destroyAllWindows()
# Open "http://127.0.0.1:5000/video_feed" to check the flask server