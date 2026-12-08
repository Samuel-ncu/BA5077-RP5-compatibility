# 43｜Picamera2 加 YOLOv8 的完整即時流程

預覽會動只是第一步。今天要練習按 q 停止，再開一次相機，確認下一次執行也能取得畫面。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-yolo`。若顯示其他環境，點右下角選上述直譯器，再按工具列的紅色停止鍵。

- `~/ba5077/chapters/ch43-yolo-camera-workflow/preview_camera_long.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch43-yolo-camera-workflow/preview_camera_long.py)）

## 停下來，再開一次

沿用第 42 章的 CSI 相機與 `~/ba5077/models/yolov8n.pt`。在 Thonny 開啟 `preview_camera_long.py` 按 Run。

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
duration_seconds = 120
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.perf_counter()
    while time.perf_counter() - start < duration_seconds:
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

點 `RP5 YOLO - press Q to stop` 視窗，再按 q。Shell 顯示 `frames:`、`elapsed seconds:`、`average FPS:` 和 `camera released` 後，再按一次 Run。若視窗能再顯示相機畫面，就能確認相機已交還給下一次執行。本程式只顯示預覽，沒有另存圖檔。

計時包含取像、YOLO 找物件、畫框與顯示。只跑幾張時，第一張推論的開銷就可能拉低 `average FPS:`。比較前先固定畫面內容、輸入尺寸和測試時間。

## 按 q 沒反應時

先點預覽視窗再按 q。若視窗卡住，按 Thonny 工具列的紅色停止鍵，關掉其他正在用相機的程式，再按 Run。若有 `No module named 'picamera2'` 或 `No module named 'ultralytics'`，檢查右下角並回第 39 章核對安裝。若系統找不到相機，返回第 12 章查看相機清單。

[查看停止後重新開啟相機的操作畫面](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/yolo-q-reopen-thonny.png)

<!-- INSTRUCTOR_NOTE: 可補充課堂比較處理速度時的計時方式 -->

## 讓預覽自己跑完

前面成功即可跳過。想比較短跑和連續預覽時，再執行同一支程式，讓 `duration_seconds = 120` 的迴圈自己結束。記下兩次 `frames:`、`elapsed seconds:` 和 `average FPS:`，看看單用張數比較會漏掉什麼。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `preview_camera_long.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch43-yolo-camera-workflow/preview_camera_long.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch43-yolo-camera-workflow/preview_camera_long.py"
```
