# 40｜用 YOLOv8 偵測一張圖

把同一張物件圖交給 YOLOv8，看看它會在哪裡畫框。我們先存一張結果圖，再從 Shell 對照框上的物件名稱和分數。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-yolo`。若顯示其他環境，點右下角選上述直譯器，再按工具列的紅色停止鍵。

- `~/ba5077/chapters/ch40-yolo-image/detect_image.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch40-yolo-image/detect_image.py)）

## 讓 YOLOv8 看這張圖

沿用第 39 章已確認非空的 `~/ba5077/models/yolov8n.pt`。輸入是 `~/ba5077/教材/圖檔/objects-board.png`，是相機拍攝螢幕上的 AI 生成物件圖。先用「檔案管理員」按 Ctrl+L 貼入路徑，雙擊 `objects-board.png` 確認它能開啟。

在 Thonny 開啟 `detect_image.py` 按 Run。

```python
from pathlib import Path

import cv2
import numpy as np
from ultralytics import YOLO

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
folder = repo / 'chapters' / 'ch40-yolo-image'
folder.mkdir(parents=True, exist_ok=True)
source_path = repo / '教材' / '圖檔' / 'objects-board.png'
if not source_path.is_file() or not source_path.stat().st_size:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
image = cv2.imdecode(np.frombuffer(source_path.read_bytes(), dtype=np.uint8), cv2.IMREAD_COLOR)
if image is None:
    raise FileNotFoundError(f'Cannot read image: {source_path}')
model = YOLO(str(weights))
result = model.predict(image, imgsz=640, device='cpu', verbose=False)[0]
if not cv2.imwrite(str(folder / 'lesson40-yolov8.png'), result.plot()):
    raise RuntimeError('無法儲存結果圖片')
print('image:', image.shape)
print('detections:', len(result.boxes))
for box in result.boxes:
    cls = int(box.cls[0])
    print('class:', model.names[cls], 'confidence:', round(float(box.conf[0]), 3))
print('saved: lesson40-yolov8.png')
```

Shell 會印出 `detections:`，後面是找到的框數。每找到一個物件就多一行 `class:` 和 `confidence:`。看到 `saved: lesson40-yolov8.png`，請雙擊 `~/ba5077/chapters/ch40-yolo-image/lesson40-yolov8.png` 開圖，對照框上的類別。這支程式沒有預覽視窗。

`predict` 回傳結果，`result.boxes` 讓我們逐框讀出類別與分數，`plot()` 把方框畫到圖上。分數反映模型對這個框的判斷，不能直接拿來當整個模型的正確率。

## 圖片或套件找不到時

若 Shell 出現 `Cannot read image:`，到 `~/ba5077/教材/圖檔/` 確認有 `objects-board.png`。若出現 `Missing weights:`，返回第 39 章的下載與非空驗證。若出現 `No module named 'ultralytics'` 或 `No module named 'cv2'`，先確認 Thonny 右下角的直譯器，再回第 39 章檢查安裝結果。

[查看帶有物件框的教材示意圖](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/lesson40-trixie-yolov8-20261110.png)

<!-- INSTRUCTOR_NOTE: 可補充實際用物件框做判斷的情境 -->

## 試試看哪些框會留下來

前面成功即可跳過。想多練習時，把 `predict` 加上 `conf=0.5` 再跑一次，先猜分數較低的框會怎麼變，再用結果圖確認。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `detect_image.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch40-yolo-image/detect_image.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch40-yolo-image/detect_image.py"
```
