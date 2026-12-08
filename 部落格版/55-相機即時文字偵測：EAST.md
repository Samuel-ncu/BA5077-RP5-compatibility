# 55｜相機即時文字偵測：EAST

原本只找一張圖的文字框，現在把輸入換成 Pi 的相機。移動文字板，看看綠框會不會跟著字一起移動。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

點 Thonny 右下角，從 aiot-edge 切回 `aiot-cv`。選自己的直譯器，再按工具列的紅色停止鍵，讓下方 Shell 使用選好的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

- `~/ba5077/chapters/ch55-east-camera/detect_text_camera.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch55-east-camera/detect_text_camera.py)）。
- 三章共用的 EAST 函式檔在 `~/ba5077/教材/範例程式/east_helpers.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/%E6%95%99%E6%9D%90/%E7%AF%84%E4%BE%8B%E7%A8%8B%E5%BC%8F/east_helpers.py)）。把整份教材保留在 `~/ba5077/`，程式會從這個位置找到函式。

## 讓文字出現在相機裡

先點 Thonny 右下角選自己的直譯器，按工具列的紅色停止鍵。確認右下角是 `aiot-cv`，再執行相機程式。

使用 [第 54 章](./54-%E6%89%BE%E5%87%BA%E5%9C%96%E4%B8%AD%E7%9A%84%E6%96%87%E5%AD%97%E6%A1%86%EF%BC%9AEAST.md) 已確認非空的 `~/ba5077/models/frozen_east_text_detection.pb`。若少這個檔案，回第 54 章下載及驗證。用「檔案管理員」打開 `~/ba5077/教材/圖檔/text-board.png`，在相機照得到的另一台螢幕顯示它。也可用印好的文字板。

先關掉其他相機預覽，然後在 Thonny 開啟 `detect_text_camera.py` 按 Run。

```python
from pathlib import Path
import sys
import time

import cv2
from picamera2 import Picamera2

repo = Path.home() / 'ba5077'
# 沿用教材的 EAST 解碼函式。
sys.path.insert(0, str(repo / '教材' / '範例程式'))
from east_helpers import detect_text

model = repo / 'models' / 'frozen_east_text_detection.pb'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing EAST model: {model}')
net = cv2.dnn.readNet(str(model))

camera = Picamera2()
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.monotonic()
    while time.monotonic() - start < 20:
        frame = camera.capture_array()
        boxes = detect_text(net, frame)
        for left, top, right, bottom in boxes:
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 180, 0), 2)
        frames += 1
        print(f'frame {frames}: {len(boxes)} boxes', flush=True)
        cv2.imshow('EAST camera - Q to stop', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.close()
    cv2.destroyAllWindows()
    print('frames:', frames)
    print('camera released')
```

視窗 `EAST camera - Q to stop` 會更新相機畫面。看到字附近出現綠框，並在 Shell 看到例如 `frame 1: 0 boxes` 或 `frame 1: 2 boxes`，就表示第一張已處理。框數隨取景變動。點預覽視窗按 q 可提早停，約 20 秒也會結束。最後有 `frames:` 和 `camera released`。本例不另存圖片或影片。

程式每次取一張畫面，沿用第 54 章同一個 `detect_text()`。框數是當下那張圖的結果。字慢慢移動，才容易觀察框在哪一刻跟上。

## 有畫面但沒框時

把鏡頭轉向文字板，讓字較大、對焦清楚、避開反光。若顯示 `Missing EAST model:`，回第 54 章驗證模型。若 `No module named 'picamera2'`，先核對右下角，再回第 00 章檢查相機系統套件。若相機忙碌，關掉其他預覽再試，仍找不到時回第 12 章查看相機清單。

<!-- INSTRUCTOR_NOTE: 可補充反光或螢幕刷新如何影響讀圖 -->

## 讓文字遠一點

前面成功即可跳過。想練習時，只改變文字板與相機的距離，再觀察框數。先在畫面清楚時記一個框數，等距離拉遠後再比較。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，只執行對應檔名的下載指令。完成後用「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

下載 `detect_text_camera.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch55-east-camera/detect_text_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch55-east-camera/detect_text_camera.py"
```
