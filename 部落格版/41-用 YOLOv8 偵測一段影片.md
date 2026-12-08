# 41｜用 YOLOv8 偵測一段影片

一段影片可以拆成一張又一張的圖。今天把同一張教材圖做成 24 張平移影格，讓 YOLO 逐張畫框，再確認輸出影片一張都沒少。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-yolo`。若顯示其他環境，點右下角選上述直譯器，再按工具列的紅色停止鍵。

- `~/ba5077/chapters/ch41-yolo-video/detect_video.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch41-yolo-video/detect_video.py)）
- `~/ba5077/chapters/ch41-yolo-video/play_video.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch41-yolo-video/play_video.py)）

## 產生影片，再把框寫回每一張

輸入圖片是 `~/ba5077/教材/圖檔/objects-board.png`，沿用第 39 章的 `~/ba5077/models/yolov8n.pt`。在 Thonny 開啟 `detect_video.py` 按 Run。

```python
from pathlib import Path
import time
import cv2
import numpy as np
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
folder = repo / 'chapters' / 'ch41-yolo-video'
folder.mkdir(parents=True, exist_ok=True)
source_path = repo / '教材' / '圖檔' / 'objects-board.png'
if not source_path.is_file() or not source_path.stat().st_size:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
source = cv2.imdecode(np.frombuffer(source_path.read_bytes(), dtype=np.uint8), cv2.IMREAD_COLOR)
if source is None:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
for name in ('lesson41-moving-input.avi', 'lesson41-moving-output.avi'):
    if (folder / name).exists():
        raise FileExistsError('Use a new folder; output exists: ' + name)
model = YOLO(str(weights))
frame_size = (480, 270)
base = cv2.resize(source, frame_size)
fps = 2.0
writer = cv2.VideoWriter(str(folder / 'lesson41-moving-input.avi'), cv2.VideoWriter_fourcc(*'MJPG'), fps, frame_size)
if not writer.isOpened():
    raise RuntimeError('Cannot create input video')
try:
    for i in range(24):
        shift = -35 + 3 * i
        matrix = np.float32([[1, 0, shift], [0, 1, 0]])
        writer.write(cv2.warpAffine(base, matrix, frame_size, borderValue=(255, 255, 255)))
finally:
    writer.release()
video = cv2.VideoCapture(str(folder / 'lesson41-moving-input.avi'))
output = cv2.VideoWriter(str(folder / 'lesson41-moving-output.avi'), cv2.VideoWriter_fourcc(*'MJPG'), fps, frame_size)
if not video.isOpened() or not output.isOpened():
    video.release()
    output.release()
    raise RuntimeError('Cannot open video input or output')
count = 0
counts = []
first = last = None
start = time.monotonic()
try:
    while True:
        ok, frame = video.read()
        if not ok:
            break
        result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
        annotated = result.plot()
        output.write(annotated)
        counts.append(len(result.boxes))
        count += 1
        if first is None:
            first = annotated.copy()
        last = annotated.copy()
finally:
    video.release()
    output.release()
elapsed = time.monotonic() - start
if count != 24 or first is None or last is None:
    raise RuntimeError(f'Expected 24 frames, got {count}')
if not cv2.imwrite(str(folder / 'lesson41-moving-first-last.png'), cv2.hconcat([first, last])):
    raise RuntimeError('Cannot save comparison image')
check = cv2.VideoCapture(str(folder / 'lesson41-moving-output.avi'))
readback = 0
try:
    while True:
        ok, _ = check.read()
        if not ok:
            break
        readback += 1
finally:
    check.release()
print('generated frames:', 24)
print('playback FPS:', fps)
print('processed frames:', count)
print('first and last detections:', counts[0], counts[-1])
print('decoded output frames:', readback)
print('elapsed seconds:', round(elapsed, 2))
print('saved: lesson41-moving-output.avi, lesson41-moving-first-last.png')
```

Shell 應有 `generated frames: 24`、`processed frames: 24`、`decoded output frames: 24` 和 `saved: lesson41-moving-output.avi, lesson41-moving-first-last.png`。這一步只存檔。到 `~/ba5077/chapters/ch41-yolo-video/` 雙擊 `lesson41-moving-first-last.png`，左邊是第一張，右邊是最後一張。`lesson41-moving-input.avi` 是沒加框的版本，`lesson41-moving-output.avi` 是加框的版本，也可用桌面播放器雙擊開啟。

`VideoCapture` 一次讀一張，`VideoWriter` 把畫過框的圖接回影片。`playback FPS: 2.0` 是播放器一秒播幾張。要估算處理速度，拿 `processed frames:` 後的張數除以 `elapsed seconds:` 後的秒數。

## 影片或素材打不開時

若出現 `output exists:`，先用「檔案管理員」把原有的兩支 AVI 移到別處，再執行。若出現 `Cannot read image:`，核對 `~/ba5077/教材/圖檔/objects-board.png`。若 `No module named 'cv2'` 或 `No module named 'ultralytics'`，檢查 Thonny 右下角並返回第 39 章完成環境安裝。若讀回張數不足 24，移走舊輸出再重跑，確認 Shell 沒有寫檔錯誤。

[查看首尾影格對照圖](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/lesson41-trixie-moving-first-last-20261110.png)

<!-- INSTRUCTOR_NOTE: 可請學生估算影片播放秒數 -->

## 想用 Thonny 播放時

前面成功即可跳過。若想用程式播放成品，再在 Thonny 執行 `play_video.py`。點 `YOLO moving video playback` 視窗，按 q 可提前停止。播完會看到 `displayed frames: 24`，提前停止時數字會較少。若出現 `Cannot open output video; run the previous example first`，先確認上一節的輸出影片存在。

```python
from pathlib import Path
import cv2

folder = Path.home() / 'ba5077/chapters/ch41-yolo-video'
video = cv2.VideoCapture(str(folder / 'lesson41-moving-output.avi'))
if not video.isOpened():
    raise RuntimeError('Cannot open output video; run the previous example first')
count = 0
try:
    while True:
        ok, frame = video.read()
        if not ok:
            break
        cv2.imshow('YOLO moving video playback', frame)
        count += 1
        if cv2.waitKey(500) & 0xFF == ord('q'):
            break
finally:
    video.release()
    cv2.destroyAllWindows()
print('displayed frames:', count)
```

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `detect_video.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch41-yolo-video/detect_video.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch41-yolo-video/detect_video.py"
```

下載 `play_video.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch41-yolo-video/play_video.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch41-yolo-video/play_video.py"
```
