from collections import Counter
from pathlib import Path
import time

import cv2
import mediapipe as mp
from mediapipe.tasks import python as tasks
from mediapipe.tasks.python import vision
from picamera2 import Picamera2

MAX_FRAMES = 50
model_path = Path.home() / 'ba5077' / 'models' / 'hand_landmarker.task'
if not model_path.is_file() or not model_path.stat().st_size:
    raise FileNotFoundError(f'Missing task model: {model_path}')
options = vision.HandLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(model_path)),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
)
counts = []
window_name = 'MediaPipe hands - Q to stop'

with vision.HandLandmarker.create_from_options(options) as detector:
    camera = Picamera2()
    try:
        camera.configure(camera.create_preview_configuration(
            main={'size': (640, 480), 'format': 'RGB888'}))
        camera.start()
        time.sleep(1)
        start = time.monotonic()
        last_timestamp = -1
        while len(counts) < MAX_FRAMES:
            frame = camera.capture_array()
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            sample = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp = max(last_timestamp + 1, int((time.monotonic() - start) * 1000))
            last_timestamp = timestamp
            hands = detector.detect_for_video(sample, timestamp).hand_landmarks
            counts.append(len(hands))

            height, width = frame.shape[:2]
            for landmarks in hands:
                for index, point in enumerate(landmarks):
                    position = (round(point.x * width), round(point.y * height))
                    cv2.circle(frame, position, 3, (0, 220, 255), -1)
                    if index in (0, 4, 8):
                        cv2.putText(frame, str(index), position, cv2.FONT_HERSHEY_SIMPLEX,
                                    0.5, (0, 220, 255), 1)
            cv2.imshow(window_name, frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        elapsed = time.monotonic() - start
        print('frames:', len(counts))
        print('hand count histogram:', dict(sorted(Counter(counts).items())))
        print('elapsed seconds:', round(elapsed, 2))
        print('average FPS:', round(len(counts) / elapsed, 2) if elapsed else 0)
    finally:
        camera.close()
        cv2.destroyAllWindows()
        print('camera released')
