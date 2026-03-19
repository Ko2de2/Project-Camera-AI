# http://127.0.0.1:5000/video_feed
# http://127.0.0.1:5000
# python app.py

import cv2
import numpy as np
from flask import Flask, Response, render_template

app = Flask(__name__)

def generate():
    capture = cv2.VideoCapture(0)
    camera_works = capture.isOpened()

    placeholder = np.zeros((480, 640, 3), np.uint8)
    placeholder[:,:] = (255, 0, 0)
    success, placeholder_bytes = cv2.imencode(".jpg", placeholder)


    try:
        while True:
            if camera_works:
                ret, frame = capture.read()

                if ret:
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
    
    except Exception as e:
        print(f"An error has occured : {e}")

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