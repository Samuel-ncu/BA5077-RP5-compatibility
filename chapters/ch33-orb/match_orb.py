from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch33-orb'
image_a = cv2.imread(str(folder / "feature-board-a.png"))
image_b = cv2.imread(str(folder / "feature-board-b.png"))
if image_a is None or image_b is None:
    raise FileNotFoundError(f"Put feature-board-a.png and feature-board-b.png in {folder}")
gray_a = cv2.cvtColor(image_a, cv2.COLOR_BGR2GRAY)
gray_b = cv2.cvtColor(image_b, cv2.COLOR_BGR2GRAY)

detector = cv2.ORB_create(nfeatures=1200)
keys_a, desc_a = detector.detectAndCompute(gray_a, None)
keys_b, desc_b = detector.detectAndCompute(gray_b, None)
if desc_a is None or desc_b is None:
    raise RuntimeError("ORB found no descriptors")
matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = sorted(matcher.match(desc_a, desc_b), key=lambda item: item.distance)
if not matches:
    raise RuntimeError("No cross-check matches")
result = cv2.drawMatches(
    image_a, keys_a, image_b, keys_b, matches[:30], None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS,
)
output = folder / "ch33-orb-matches.png"
if not cv2.imwrite(str(output), result):
    raise OSError(f"Cannot save {output.name}")
print("ORB keypoints:", len(keys_a), len(keys_b))
print("ORB cross-check matches:", len(matches))
print("saved:", output.name)
