# 48｜相機即時影像分類：MobileNetV1

把上一章的分類器接到相機，桌上的東西一換，畫面左上角的答案會不會跟著變？今天先跑 50 張，再試按 q 提早停。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用 `~/venvs/aiot-edge`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-edge/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-edge`。若還在其他環境，點右下角選上面的直譯器，再按工具列的紅色停止鍵。

`~/ba5077/chapters/ch48-litert-camera/classify_camera.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch48-litert-camera/classify_camera.py)）。

## 讓 MobileNetV1 看相機

先確認共用的 `~/ba5077/models/mobilenet.tflite`、`~/ba5077/models/mobilenet-labels.txt` 都在「檔案管理員」看得到。若少任何一個，回 [第 47 章](./47-%E8%BC%95%E9%87%8F%E6%A8%A1%E5%9E%8B%E5%85%A5%E9%96%80%EF%BC%9ATensorFlow%20Lite%EF%BC%8FLiteRT.md) 的模型準備段下載並做非空驗證。

使用已接好的 CSI 相機。先關掉其他相機預覽，把一件物品放進畫面。如果用教材圖，請在另一個相機照得到的螢幕上開啟 `~/ba5077/教材/圖檔/objects-board.png`。在 Thonny 開啟 `classify_camera.py` 按 Run。

```python
from pathlib import Path
from importlib.metadata import version
import sys
import time

import cv2
import numpy as np
from ai_edge_litert.interpreter import Interpreter
from picamera2 import Picamera2

# 設為 False 時只在 Shell 顯示分類摘要。
SHOW_PREVIEW = True
MAX_FRAMES = 50
repo = Path.home() / 'ba5077'
models = repo / 'models'
model_path = models / 'mobilenet.tflite'
labels_path = models / 'mobilenet-labels.txt'
for path in (model_path, labels_path):
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(f'Missing model or labels: {path}')
labels = labels_path.read_text(encoding='utf-8').splitlines()
model = Interpreter(model_path=str(model_path))
model.allocate_tensors()
inp = model.get_input_details()[0]
out = model.get_output_details()[0]
if tuple(inp['shape']) != (1, 224, 224, 3) or inp['dtype'] != np.uint8:
    raise RuntimeError('此範例需要 224x224 RGB uint8 MobileNetV1 模型')
print('Python:', sys.version.split()[0], 'LiteRT:', version('ai-edge-litert'),
      'OpenCV:', cv2.__version__, 'NumPy:', np.__version__, flush=True)
print('preview:', SHOW_PREVIEW, flush=True)
camera = Picamera2()
count = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    begin = time.perf_counter()
    while count < MAX_FRAMES:
        frame = camera.capture_array()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb = cv2.resize(rgb, (224, 224))
        model.set_tensor(inp['index'], np.expand_dims(rgb, 0))
        model.invoke()
        raw = model.get_tensor(out['index'])[0]
        scale, zero = out['quantization']
        scores = (raw.astype(np.float32) - zero) * scale
        if len(labels) != len(scores):
            raise RuntimeError('標籤數與模型輸出數不一致')
        i = int(np.argmax(scores))
        count += 1
        if count in (1, 10, 25, 50):
            print(f'frame {count}: {labels[i]} {scores[i]:.4f}', flush=True)
        if SHOW_PREVIEW:
            cv2.putText(frame, f'{labels[i]} {scores[i]:.3f}', (10, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow('LiteRT camera - Q to stop', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    elapsed = time.perf_counter() - begin
    print('frames:', count, 'elapsed seconds:', round(elapsed, 2),
          'average FPS:', round(count / elapsed, 2) if elapsed else 0, flush=True)
finally:
    camera.close()
    if SHOW_PREVIEW:
        cv2.destroyAllWindows()
    print('camera released', flush=True)
```

Shell 先印 `preview: True`。預覽視窗名為 `LiteRT camera - Q to stop`，左上角顯示分類名稱與分數。完整跑完會印出以 `frames: 50 elapsed seconds:` 開頭的摘要，後面接實際耗時與 `average FPS:`。點預覽視窗再按 q 可提早停，最後會印 `camera released`。本程式不另存照片或影片。

相機每取一張，程式就縮成 224 × 224 再分類。`argmax` 只挑分數最高的一項，所以就算鏡頭前沒明顯物品，程式仍會顯示一個類別。比較結果時，先問它和你眼前的畫面是否相符。

## 相機或模型打不開時

若 Shell 顯示 `Missing model or labels:`，按最後一行的路徑回第 47 章檢查檔案。若顯示 `No module named 'picamera2'` 或 `No module named 'ai_edge_litert'`，確認 Thonny 右下角的環境，並回第 47 章檢查匯入。若相機忙碌，先關掉其他預覽程式再執行，仍找不到相機時回第 12 章查看相機清單。

[查看分類文字疊在相機畫面的示意](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/supp8-trixie-litert-preview-20261110.png)

<!-- INSTRUCTOR_NOTE: 可補充分類結果受背景影響的課堂例子 -->

## 把預覽關掉再比一次

前面成功即可跳過。想比較顯示視窗的開銷時，改 `SHOW_PREVIEW = False` 再執行。這次應印出 `preview: False`，沒有視窗是正常的。從兩次 Shell 摘要抄下 `average FPS:`，比較同一場景的速度。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，用以下指令單獨補檔。下載後到「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch48-litert-camera/classify_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch48-litert-camera/classify_camera.py"
```
