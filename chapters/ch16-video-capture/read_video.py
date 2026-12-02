from pathlib import Path
import cv2

video = cv2.VideoCapture(str(Path.home() / "ch16-camera.mp4"))
print("opened", video.isOpened(), "fps", round(video.get(cv2.CAP_PROP_FPS), 2))
count = 0
shape = None
while True:
    ok, frame = video.read()
    if not ok:
        break
    count += 1
    shape = frame.shape
video.release()
print("frames read", count, "shape", shape)
