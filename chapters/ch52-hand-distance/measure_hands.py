from pathlib import Path

import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector

repo = Path.home() / 'ba5077'
model = repo / 'models' / 'hand_landmarker.task'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing task model: {model}')


class LocalHandDetector(HandDetector):
    # CVZone 2.0 從這個路徑讀取已下載的模型。
    MODEL_NAME = str(model)


image_path = repo / '教材' / '圖檔' / 'facehand-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None or image.shape[0] < 650 or image.shape[1] < 1100:
    raise ValueError(f'Cannot read or crop image: {image_path}')
hand = image[100:650, 720:1100]
pair = np.hstack((cv2.flip(hand, 1), hand))

detector = LocalHandDetector(staticMode=True, maxHands=2)
try:
    hands, annotated = detector.findHands(pair, draw=True, flipType=False)
    print('hands:', len(hands), 'hand points:', [len(hand['lmList']) for hand in hands])
    if len(hands) == 2:
        first = hands[0]['lmList'][8][:2]
        second = hands[1]['lmList'][8][:2]
        distance, _, annotated = detector.findDistance(first, second, annotated)
        print('distance pixels:', round(distance, 2))
    else:
        print('distance unavailable: need exactly two hands')
finally:
    detector.detector.close()

output = repo / 'chapters' / 'ch52-hand-distance' / 'ch52-hand-distance.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), annotated):
    raise OSError(f'Cannot save image: {output}')
print('saved:', output.name)
