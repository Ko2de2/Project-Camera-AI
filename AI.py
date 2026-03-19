import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
Objects = ["person", "phone"]

# Modify the frame
def yolo_detector(frame):
    results = model(frame, verbose=False)

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            
            if label not in Objects:
                continue

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

    return frame

# Create the function to implement new frame
def detect(frame):
    if frame is not None:
        frame = yolo_detector(frame)
    return frame