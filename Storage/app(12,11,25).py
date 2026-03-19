import cv2
import numpy as np
from flask import Flask, Response

app = Flask(__name__)

class Camera:
    def __init__(self):
        self.capture = cv2.VideoCapture(0)

    def Is_Working(self):
        self.Working = self.capture.isOpened()

    def get_frames(self):
        if self.Working:
            self.ret, self.frame = self.capture.read()
            return self.ret, self.frame
        if not self.Working:
            placeholder = np.zeros((480, 640, 3), np.uint8)
            placeholder[:,:] = (255, 0, 0)
            self.success, self.placeholder_bytes = cv2.imencode(".jpg", placeholder)

    def cleanup(self):



def generate():
    capture = cv2.VideoCapture(0)
    camera_works = capture.isOpened()

    # To check if the camera is available and connected
    #if not camera_works:
        #print("Couldn't open")
        #exit()

    #Create a placeholder
    placeholder = np.zeros((480, 640, 3), np.uint8)
    placeholder[:,:] = (255, 0, 0)
    success, placeholder_bytes = cv2.imencode(".jpg", placeholder)


    try:
        while True:
            if camera_works:
                ret, frame = capture.read()

                if ret:
                # Convert to bytes
                    success, buffer = cv2.imencode(".jpg", frame)
                    if success:
                        frame_bytes = buffer.tobytes()
                        print(f"frame to bytes completed, Length: {len(frame_bytes)} bytes")
                    else:
                        frame_bytes = placeholder_bytes.tobytes()
                else: 
                    frame_bytes = placeholder_bytes.tobytes()
            else:
                frame_bytes = placeholder_bytes.tobytes()
                        
            yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

    finally:
        if camera_works:
            print("Releasing camera...")
            capture.release()
            cv2.destroyAllWindows()
        print("Stream ended")

@app.route('/video_feed')
def video_feed():
    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    return '''
    <html>
    <head>
        <title>Camera Stream</title>
    </head>
    <body>
        <h1>Camera Stream</h1>
        <img src="/video_feed" width="640" height="480">
    </body>
    </html>
    '''
# Index is the skeleton of a website (so HTML is skeleton)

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