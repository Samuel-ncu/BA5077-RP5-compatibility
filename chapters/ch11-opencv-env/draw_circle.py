from pathlib import Path

import cv2
import numpy as np

canvas = np.zeros((180, 320, 3), dtype=np.uint8)
cv2.circle(canvas, (160, 90), 45, (0, 255, 0), 3)
output = Path.home() / "aiot-circle.png"
if not cv2.imwrite(str(output), canvas):
    raise OSError(output)
print(cv2.__version__, output)
