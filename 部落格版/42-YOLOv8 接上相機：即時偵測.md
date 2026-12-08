# 42｜YOLOv8 接上相機：即時偵測

相機一開就看見視窗，有時反而很難找問題。我們先取四張圖，在 Shell 看尺寸和框數，再開一個會自己結束的即時預覽。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-yolo`。若顯示其他環境，點右下角選上述直譯器，再按工具列的紅色停止鍵。

- `~/ba5077/chapters/ch42-yolo-camera/detect_four_frames.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch42-yolo-camera/detect_four_frames.py)）
- `~/ba5077/chapters/ch42-yolo-camera/preview_camera.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch42-yolo-camera/preview_camera.py)）

## 讓相機先交出四張畫面

使用已接在 Pi 上的 CSI 相機，並先關掉其他預覽相機的程式。如果要用教材圖，可開啟第 40 章的 `~/ba5077/教材/圖檔/objects-board.png`，讓另一個螢幕顯示圖樣，把該螢幕放在鏡頭能照到的位置。也可以把杯子放在鏡頭前。沿用 `~/ba5077/models/yolov8n.pt`，在 Thonny 執行 `detect_four_frames.py`。

```python
from pathlib import Path

import time
from picamera2 import Picamera2
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
model = YOLO(str(weights))
camera = Picamera2()
counts = []
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.perf_counter()
    for index in range(4):
        frame = camera.capture_array()
        result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
        counts.append(len(result.boxes))
        print('frame:', index + 1, 'shape:', frame.shape,
              'detections:', counts[-1], flush=True)
    elapsed = time.perf_counter() - start
finally:
    camera.close()
print('processed:', len(counts))
print('elapsed seconds:', round(elapsed, 2))
print('average FPS:', round(len(counts) / elapsed, 2))
```

看到 `processed: 4`，再看每行 `frame:`、`shape:` 和 `detections:`。框數可以是 0。這個步驟沒有預覽視窗，也沒有寫圖檔。

## 打開有框的預覽

在 Thonny 開啟 `preview_camera.py` 按 Run。點 `RP5 YOLO - press Q to stop` 視窗，按 q 可提前停止。讓程式自己跑約 20 秒也會結束。

```python
from pathlib import Path

import time
import cv2
from picamera2 import Picamera2
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
model = YOLO(str(weights))
camera = Picamera2()
frames = 0
start = None
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.perf_counter()
    while time.perf_counter() - start < 20:
        frame = camera.capture_array()
        result = model.predict(frame, imgsz=320, device='cpu', verbose=False)[0]
        cv2.imshow('RP5 YOLO - press Q to stop', result.plot())
        frames += 1
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    elapsed = time.perf_counter() - start
finally:
    camera.close()
    cv2.destroyAllWindows()
print('frames:', frames)
print('elapsed seconds:', round(elapsed, 2))
print('average FPS:', round(frames / elapsed, 2) if elapsed else 0)
print('camera released')
```

成功時視窗會持續更新。停止後 Shell 有 `frames:`、`elapsed seconds:`、`average FPS:` 和 `camera released`。`capture_array()` 從相機取到當下的畫面，`predict` 找物件，`plot()` 再把框疊到同一張圖上。

[查看相機預覽的方框示意](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/lesson42-trixie-camera-yolo-preview-20261112.jpg)

## 開不了相機時

若有 `No module named 'picamera2'`，先確認右下角，再回第 39 章核對安裝腳本的相機套件檢查。若看到 `IndexError: list index out of range` 或相機忙碌，關掉其他相機預覽後重試。若仍找不到相機，回第 12 章用相機清單指令確認系統找得到相機。若畫面更新但沒框，先把桌燈打開，讓物品移到畫面中央。

<!-- INSTRUCTOR_NOTE: 可補充課堂上鏡頭和素材螢幕的擺法 -->

## 改變物品位置再看一次

前面成功即可跳過。想練習時，把物品從畫面中間移到角落，觀察框有沒有跟上，再比較停止後的 `average FPS:`。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `detect_four_frames.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch42-yolo-camera/detect_four_frames.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch42-yolo-camera/detect_four_frames.py"
```

下載 `preview_camera.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch42-yolo-camera/preview_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch42-yolo-camera/preview_camera.py"
```
