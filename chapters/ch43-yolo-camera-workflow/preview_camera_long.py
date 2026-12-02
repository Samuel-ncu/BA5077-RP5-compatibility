from pathlib import Path

import time
import cv2
from picamera2 import Picamera2
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
model = YOLO(str(weights))
camera = Picamera2()
duration_seconds = 120
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.perf_counter()
    while time.perf_counter() - start < duration_seconds:
        frame = camera.capture_array()
        result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
        cv2.imshow('RP5 YOLO - press Q to stop', result.plot())
        frames += 1
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    elapsed = time.perf_counter() - start
finally:
    camera.close()
    cv2.destroyAllWindows()
print('frames:', frames)
print('elapsed seconds:', round(elapsed, 2))
print('average FPS:', round(frames / elapsed, 2) if elapsed else 0)
print('camera released')
