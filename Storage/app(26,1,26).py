# http://127.0.0.1:5000/video_feed
# http://127.0.0.1:5000
# python app.py

from flask import Flask, Response, render_template
from camera import Camera
import cv2

app = Flask(__name__)

def generate():
    cam = Camera(0)
    fallback = cam.create_placeholder()

    # Modify the frame
    def fake_detector(frame): 
            h, w, _ = frame.shape 
            cv2.rectangle(frame, (50, 50), (w-50, h-50), (0, 255, 0), 2) 
            cv2.putText( frame, "FAKE AI", (60, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2 ) 
            return frame

    try:
        while True:
            frame = cam.read()
            # Use the new frame
            if frame is not None:
                frame = fake_detector(frame)

            frame_bytes = cam.encode(frame) if frame is not None else None
            if frame_bytes is None:
                frame_bytes = fallback
            
            yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

    finally:
        cam.release()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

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