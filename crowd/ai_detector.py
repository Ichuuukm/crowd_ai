import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_people(video_path):

    cap = cv2.VideoCapture(video_path)

    max_people = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame)

        people = 0

        for r in results:
            for box in r.boxes:

                if int(box.cls[0]) == 0:
                    people += 1

        if people > max_people:
            max_people = people

    cap.release()

    return max_people