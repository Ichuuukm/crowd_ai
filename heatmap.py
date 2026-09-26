"""
Standalone heatmap visualization runner.
Usage:
    python heatmap.py [optional_video_path]
"""
import sys
import os
import cv2
import numpy as np
from ultralytics import YOLO

def main():
    video_source = sys.argv[1] if len(sys.argv) > 1 else "media/camera_videos/1.mp4"
    if not os.path.exists(video_source):
        print(f"Video file not found: {video_source}")
        return

    print(f"Loading YOLO model and processing: {video_source}")
    model = YOLO("yolov8n.pt")
    cap = cv2.VideoCapture(video_source)
    if not cap.isOpened():
        print(f"Failed to open video source: {video_source}")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0

    has_display = bool(os.environ.get("DISPLAY"))
    writer = None
    out_file = "media/heatmap_output.mp4"
    if not has_display:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        writer = cv2.VideoWriter(out_file, fourcc, fps, (width, height))
        print(f"Headless environment detected (no GUI DISPLAY). Saving output to: {out_file}")

    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_idx += 1
        heatmap = np.zeros(frame.shape[:2], dtype=np.float32)
        results = model(
            frame,
            conf=0.10,
            imgsz=960,
            iou=0.50,
            classes=[0],
            verbose=False
        )

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                if cls == 0:  # person
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)
                    cv2.circle(heatmap, (cx, cy), 40, 1, -1)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        heatmap = cv2.GaussianBlur(heatmap, (51, 51), 0)
        heatmap_color = cv2.applyColorMap(np.uint8(255 * heatmap), cv2.COLORMAP_JET)
        blended = cv2.addWeighted(frame, 0.7, heatmap_color, 0.5, 0)

        if has_display:
            try:
                cv2.imshow("Crowd Heatmap", blended)
                if cv2.waitKey(1) == 27:
                    break
            except Exception:
                has_display = False
        
        if writer is not None:
            writer.write(blended)
            if frame_idx % 30 == 0:
                print(f"Processed frame {frame_idx}...")

    cap.release()
    if writer is not None:
        writer.release()
        print(f"Finished! Heatmap video saved to: {out_file}")
    if has_display:
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
