import os
import cv2
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "yolov8n.pt")
model = YOLO(MODEL_PATH)

def detect_people(video_path, sample_rate=15, conf=0.10, imgsz=960, iou=0.50):

    if not video_path or not os.path.exists(video_path):
        return 0

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return 0

    max_people = 0
    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1
        # Sample frames to keep web responses snappy
        if frame_count % sample_rate != 0:
            continue

        results = model(
            frame,
            conf=conf,
            imgsz=imgsz,
            iou=iou,
            classes=[0],
            verbose=False
        )

        people = 0

        for r in results:
            for box in r.boxes:

                if int(box.cls[0]) == 0:
                    people += 1

        if people > max_people:
            max_people = people

    cap.release()

    return max_people