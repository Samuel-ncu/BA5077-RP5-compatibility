from pathlib import Path

import cv2
import numpy as np
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
folder = repo / 'chapters' / 'ch40-yolo-image'
folder.mkdir(parents=True, exist_ok=True)
source_path = repo / '教材' / '圖檔' / 'objects-board.png'
if not source_path.is_file() or not source_path.stat().st_size:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
image = cv2.imdecode(np.frombuffer(source_path.read_bytes(), dtype=np.uint8), cv2.IMREAD_COLOR)
if image is None:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
model = YOLO(str(weights))
result = model.predict(image, imgsz=640, device='cpu', verbose=False)[0]
if not cv2.imwrite(str(folder / 'lesson40-yolov8.png'), result.plot()):
    raise RuntimeError('無法儲存結果圖片')
print('image:', image.shape)
print('detections:', len(result.boxes))
for box in result.boxes:
    cls = int(box.cls[0])
    print('class:', model.names[cls], 'confidence:', round(float(box.conf[0]), 3))
print('saved: lesson40-yolov8.png')
