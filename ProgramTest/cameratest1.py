import cv2
import numpy as np
from flask import Flask, Response

app = Flask(__name__)

def generate():
    capture = cv2.VideoCapture(0)

    # To check if the camera is available and connected
    if not capture.isOpened():
        print("Couldn't open")
        exit()
    try:
        while True:
            ret, frame = capture.read()

            if not ret:
                print("No ret")
                break

            # Convert to bytes
            success, bu = cv2.imencode(".jpg", frame)
            if success:
                byte_string = bu.tobytes()
                print(f"frame to bytes completed, Length: {len(byte_string)} bytes")
            else:
                print("Error to encode")

            yield (b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' + byte_string + b'\r\n')

    finally:
        print("Releasing camera...")
        capture.release()
        cv2.destroyAllWindows()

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

