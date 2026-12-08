from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch37-dnn'
image = cv2.imread(str(folder / 'facehand-board.png'))
if image is None:
    raise RuntimeError('找不到 facehand-board.png')
weights = folder / 'opencv_face_detector_uint8.pb'
config = folder / 'opencv_face_detector.pbtxt'
for model_file in (weights, config):
    if not model_file.is_file():
        raise FileNotFoundError(model_file)
net = cv2.dnn.readNetFromTensorflow(str(weights), str(config))
blob = cv2.dnn.blobFromImage(image, 1.0, (300, 300), (104, 117, 123), swapRB=False, crop=False)
net.setInput(blob)
output = net.forward()
height, width = image.shape[:2]
scores = []
for detection in output[0, 0]:
    confidence = float(detection[2])
    if confidence < 0.5:
        continue
    x1, y1, x2, y2 = (detection[3:7] * [width, height, width, height]).astype(int)
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(width-1, x2), min(height-1, y2)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 3)
    scores.append(round(confidence, 3))
if not cv2.imwrite(str(folder / 'ch37-dnn-result.png'), image):
    raise RuntimeError('無法儲存結果')
print('output shape:', output.shape)
print('faces above threshold:', len(scores))
print('confidence scores:', scores)
print('saved: ch37-dnn-result.png')
