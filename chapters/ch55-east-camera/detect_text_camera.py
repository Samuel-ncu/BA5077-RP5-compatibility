from pathlib import Path
import sys
import time

import cv2
from picamera2 import Picamera2

repo = Path.home() / 'ba5077'
# 沿用教材的 EAST 解碼函式。
sys.path.insert(0, str(repo / '教材' / '範例程式'))
from east_helpers import detect_text

model = repo / 'models' / 'frozen_east_text_detection.pb'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing EAST model: {model}')
net = cv2.dnn.readNet(str(model))

camera = Picamera2()
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.monotonic()
    while time.monotonic() - start < 20:
        frame = camera.capture_array()
        boxes = detect_text(net, frame)
        for left, top, right, bottom in boxes:
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 180, 0), 2)
        frames += 1
        print(f'frame {frames}: {len(boxes)} boxes', flush=True)
        cv2.imshow('EAST camera - Q to stop', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.close()
    cv2.destroyAllWindows()
    print('frames:', frames)
    print('camera released')
