from pathlib import Path
import sys

import cv2
import numpy as np

repo = Path.home() / 'ba5077'
# 沿用教材的 EAST 解碼函式。
sys.path.insert(0, str(repo / '教材' / '範例程式'))
from east_helpers import detect_text

model = repo / 'models' / 'frozen_east_text_detection.pb'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing EAST model: {model}')
net = cv2.dnn.readNet(str(model))

image_path = repo / '教材' / '圖檔' / 'text-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')

boxes = detect_text(net, image)
for left, top, right, bottom in boxes:
    cv2.rectangle(image, (left, top), (right, bottom), (0, 180, 0), 2)

output = repo / 'chapters' / 'ch54-east-image' / 'ch54-text-boxes.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), image):
    raise OSError(f'Cannot save image: {output}')
print('EAST boxes:', len(boxes))
print('saved:', output.name)
