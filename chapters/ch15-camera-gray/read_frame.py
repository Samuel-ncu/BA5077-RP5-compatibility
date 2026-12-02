import cv2
from picamera2 import Picamera2

with Picamera2() as camera:
    config = camera.create_preview_configuration(main={"size": (320, 240), "format": "RGB888"})
    camera.configure(config)
    camera.start()
    frame = camera.capture_array()

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
print("彩色", frame.shape, "灰階", gray.shape)
print("中央像素亮度", gray[gray.shape[0] // 2, gray.shape[1] // 2])
