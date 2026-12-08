from pathlib import Path
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch25-hull'

board = cv2.imread(str(folder / 'concave-board.png'))
if board is None:
    raise RuntimeError('找不到 concave-board.png')
gray = cv2.cvtColor(board, cv2.COLOR_BGR2GRAY)
_, mask = cv2.threshold(gray, 90, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if not contours:
    raise RuntimeError('找不到輪廓，請檢查相機畫面、座標及閾值')
contour = max(contours, key=cv2.contourArea)
hull = cv2.convexHull(contour, returnPoints=False)
defects = cv2.convexityDefects(contour, hull)
deep = [] if defects is None else [d for d in defects if d[0][3] / 256.0 > 10]
cv2.drawContours(board, [cv2.convexHull(contour)], -1, (0, 255, 0), 3)
for defect in deep:
    far_index = defect[0][2]
    x, y = (int(v) for v in contour[far_index, 0])
    cv2.circle(board, (x, y), 8, (0, 0, 255), -1)
if not cv2.imwrite(str(folder / 'ch25-photo-hull.png'), board):
    raise RuntimeError('無法儲存結果')
print('hull vertices:', len(hull))
print('defects deeper than 10 pixels:', len(deep))
print('saved: ch25-photo-hull.png')
