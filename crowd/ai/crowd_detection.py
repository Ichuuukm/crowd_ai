import os
import cv2
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, "yolov8n.pt")
model = YOLO(MODEL_PATH)


def detect_people(video, conf=0.10, imgsz=960, iou=0.50):

    cap = cv2.VideoCapture(video)

    while True:

        ret, frame = cap.read()
        if not ret:
            break

        results = model(
            frame,
            conf=conf,
            imgsz=imgsz,
            iou=iou,
            classes=[0],
            verbose=False
        )

        people_count = 0

        for r in results:

            for box in r.boxes:

                cls = int(box.cls[0])

                if cls == 0:   # person

                    people_count += 1

                    x1,y1,x2,y2 = map(int,box.xyxy[0])

                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        cv2.putText(frame,
        f"People Count: {people_count}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,0,255),
        2)

        cv2.imshow("Live Crowd Detection",frame)

        if cv2.waitKey(1)==27:
            break

    cap.release()
    cv2.destroyAllWindows()