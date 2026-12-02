from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as tasks
from mediapipe.tasks.python import vision

repo = Path.home() / 'ba5077'
hand_path = repo / 'models' / 'hand_landmarker.task'
face_path = repo / 'models' / 'face_landmarker.task'
for path in (hand_path, face_path):
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(f'Missing task model: {path}')

image_path = repo / '教材' / '圖檔' / 'facehand-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')
rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
sample = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

hand_options = vision.HandLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(hand_path)), num_hands=2)
face_options = vision.FaceLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(face_path)), num_faces=1)

with vision.HandLandmarker.create_from_options(hand_options) as detector:
    hands = detector.detect(sample).hand_landmarks
with vision.FaceLandmarker.create_from_options(face_options) as detector:
    faces = detector.detect(sample).face_landmarks

height, width = image.shape[:2]
for landmarks in faces:
    for point in landmarks:
        cv2.circle(image, (round(point.x * width), round(point.y * height)),
                   1, (255, 200, 0), -1)
for landmarks in hands:
    for point in landmarks:
        cv2.circle(image, (round(point.x * width), round(point.y * height)),
                   4, (0, 220, 255), -1)

output = repo / 'chapters' / 'ch49-mediapipe-image' / 'ch49-landmarks.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), image):
    raise OSError(f'Cannot save image: {output}')
print('hands:', len(hands), 'hand points:', [len(points) for points in hands])
print('faces:', len(faces), 'face points:', [len(points) for points in faces])
print('saved:', output.name)
