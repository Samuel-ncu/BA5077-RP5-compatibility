from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as tasks
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision.face_landmarker import FaceLandmarksConnections

IMAGE_NAME = 'facehand-board.png'
repo = Path.home() / 'ba5077'
model = repo / 'models' / 'face_landmarker.task'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing task model: {model}')
image_path = repo / '教材' / '圖檔' / IMAGE_NAME
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
sample = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
options = vision.FaceLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(model)), num_faces=1)
with vision.FaceLandmarker.create_from_options(options) as detector:
    faces = detector.detect(sample).face_landmarks

height, width = image.shape[:2]
mesh = FaceLandmarksConnections
for points in faces:
    pixels = [(round(point.x * width), round(point.y * height)) for point in points]
    for link in mesh.FACE_LANDMARKS_TESSELATION:
        cv2.line(image, pixels[link.start], pixels[link.end], (150, 180, 0), 1)
    for link in mesh.FACE_LANDMARKS_LEFT_IRIS + mesh.FACE_LANDMARKS_RIGHT_IRIS:
        cv2.line(image, pixels[link.start], pixels[link.end], (0, 220, 255), 2)

output = repo / 'chapters' / 'ch51-face-mesh' / 'ch51-face-mesh.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), image):
    raise OSError(f'Cannot save image: {output}')
print('faces:', len(faces), 'face points:', [len(points) for points in faces])
print('saved:', output.name)
