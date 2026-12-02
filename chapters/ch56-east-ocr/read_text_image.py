from pathlib import Path
import subprocess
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


def read_region(image):
    ok, png = cv2.imencode('.png', image)
    if not ok:
        raise ValueError('Cannot encode crop')
    result = subprocess.run(
        ['tesseract', 'stdin', 'stdout', '-l', 'eng', '--psm', '7'],
        input=png.tobytes(), capture_output=True,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode('utf-8', errors='replace').strip())
    return ' '.join(result.stdout.decode('utf-8').split())


image_path = repo / '教材' / '圖檔' / 'text-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')

boxes = sorted(detect_text(net, image), key=lambda box: (box[1], box[0]))
height, width = image.shape[:2]
annotated = image.copy()
print('EAST boxes:', len(boxes), flush=True)
for number, (left, top, right, bottom) in enumerate(boxes, 1):
    crop = image[max(0, top - 5):min(height, bottom + 5),
                 max(0, left - 5):min(width, right + 5)]
    text = read_region(crop)
    print(f"{number}: ({left}, {top}, {right}, {bottom}) {text!r}", flush=True)
    cv2.rectangle(annotated, (left, top), (right, bottom), (0, 180, 0), 2)
    cv2.putText(annotated, str(number), (left, max(20, top - 5)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

output = repo / 'chapters' / 'ch56-east-ocr' / 'ch56-ocr-boxes.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), annotated):
    raise OSError(f'Cannot save image: {output}')
print('saved:', output.name)
