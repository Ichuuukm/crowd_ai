import os
import cv2
import numpy as np
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, "yolov8n.pt")
model = YOLO(MODEL_PATH)

def run_heatmap(video_source, output_path=None, conf=0.10, imgsz=960, iou=0.50):

    cap = cv2.VideoCapture(video_source)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        heatmap = np.zeros(frame.shape[:2], dtype=np.float32)

        results = model(
            frame,
            conf=conf,
            imgsz=imgsz,
            iou=iou,
            classes=[0],
            verbose=False
        )

        for r in results:

            for box in r.boxes:

                cls = int(box.cls[0])

                if cls == 0:  # person

                    x1,y1,x2,y2 = map(int, box.xyxy[0])

                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)

                    # Heatmap point
                    cv2.circle(heatmap,(cx,cy),40,1,-1)

                    # Bounding box
                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        heatmap = cv2.GaussianBlur(heatmap,(51,51),0)

        heatmap_color = cv2.applyColorMap(
            np.uint8(255 * heatmap),
            cv2.COLORMAP_JET
        )

        frame = cv2.addWeighted(frame,0.7,heatmap_color,0.5,0)

        cv2.imshow("Crowd Heatmap",frame)

        if cv2.waitKey(1)==27:
            break

    cap.release()
    cv2.destroyAllWindows()