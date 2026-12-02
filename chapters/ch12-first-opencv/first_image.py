import sys

import cv2
import numpy as np

print("Hello, Pi!", sys.executable)
image = np.zeros((2, 3, 3), dtype=np.uint8)
image[0, 1] = (0, 255, 0)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
print("彩色", image.shape, "灰階", gray.shape)
print(gray)
