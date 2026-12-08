from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch31-features'
image_a = cv2.imread(str(folder / "feature-board-a.png"))
image_b = cv2.imread(str(folder / "feature-board-b.png"))
if image_a is None or image_b is None:
    raise FileNotFoundError(f"Put feature-board-a.png and feature-board-b.png in {folder}")
gray_a = cv2.cvtColor(image_a, cv2.COLOR_BGR2GRAY)
gray_b = cv2.cvtColor(image_b, cv2.COLOR_BGR2GRAY)

detectors = [("SIFT", cv2.SIFT_create()), ("ORB", cv2.ORB_create(nfeatures=1200))]
try:
    detectors.insert(1, ("SURF", cv2.xfeatures2d.SURF_create()))
except (AttributeError, cv2.error):
    print("SURF unavailable in this OpenCV build")

for name, detector in detectors:
    keys_a = detector.detect(gray_a, None)
    keys_b = detector.detect(gray_b, None)
    marked_a = cv2.drawKeypoints(image_a, keys_a, None, color=(0, 255, 0))
    marked_b = cv2.drawKeypoints(image_b, keys_b, None, color=(0, 255, 0))
    output = folder / f"ch31-{name.lower()}-points.png"
    if not cv2.imwrite(str(output), cv2.hconcat([marked_a, marked_b])):
        raise OSError(f"Cannot save {output.name}")
    print(name, "keypoints:", len(keys_a), len(keys_b))
    print("saved:", output.name)
