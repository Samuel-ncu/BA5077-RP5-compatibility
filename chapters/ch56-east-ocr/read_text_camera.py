from pathlib import Path
import subprocess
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


camera = Picamera2()
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.monotonic()
    while time.monotonic() - start < 25:
        frame = camera.capture_array()
        boxes = sorted(detect_text(net, frame), key=lambda box: (box[1], box[0]))
        height, width = frame.shape[:2]
        texts = []
        shown = frame.copy()
        for left, top, right, bottom in boxes:
            crop = frame[max(0, top - 5):min(height, bottom + 5),
                         max(0, left - 5):min(width, right + 5)]
            texts.append(read_region(crop))
            cv2.rectangle(shown, (left, top), (right, bottom), (0, 180, 0), 2)
        frames += 1
        print(f'frame {frames}: {len(boxes)} boxes; {texts}', flush=True)
        cv2.imshow('EAST and Tesseract - Q to stop', shown)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.close()
    cv2.destroyAllWindows()
    print('frames:', frames)
    print('camera released')
