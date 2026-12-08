from pathlib import Path
import numpy as np
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch22-roi'
image = np.zeros((240, 320, 3), dtype=np.uint8)
roi = image[30:110, 50:150]
roi[:] = (0, 255, 0)
if not cv2.imwrite(str(folder / 'ch22-roi.png'), image):
    raise RuntimeError('image save failed')
print('image', image.shape)
print('ROI', roi.shape)
