# 38｜第一個物件偵測器：YOLOv4-tiny

在一張圖上找出杯子、蘋果和香蕉。先存下標註圖，想接相機再做後面的補充。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整範例路徑：`~/ba5077/chapters/ch38-yolo-tiny/detect_objects.py`
- [GitHub 檢視 detect_objects.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch38-yolo-tiny/detect_objects.py)

這張圖是相機拍攝螢幕上顯示的生成素材。單張圖練習直接讀檔。在 Pi 的「檔案管理員」把 `~/ba5077/教材/圖檔/objects-board.png` 複製到 `~/ba5077/chapters/ch38-yolo-tiny/objects-board.png`，和 .py 放在一起。若只有程式單檔，可從[教材原圖 objects-board.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/objects-board.png) 下載，保留檔名並放到 .py 旁。其他帳號請改用自己的資料夾。

## 把模型檔放到程式旁

**前面成功即可跳過。** 若本課資料夾已經有下列完整檔案，直接到「在 Thonny 執行」。缺哪個檔才執行那一格。請先依第 00 章下載完整教材，讓 Pi 的資料夾已存在，再開啟「終端機」。如果同名檔不完整，先在檔案管理員將它改名，再重新下載。

下載 yolov4-tiny.cfg。完成後，用 Pi 的檔案管理員確認 `~/ba5077/chapters/ch38-yolo-tiny/yolov4-tiny.cfg` 存在且大小不是 0。若 curl 回報 404，請核對網址；若無法開啟寫入的檔案，請先確認教材資料夾位置。

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch38-yolo-tiny/yolov4-tiny.cfg" "https://raw.githubusercontent.com/AlexeyAB/darknet/master/cfg/yolov4-tiny.cfg"
```

下載 yolov4-tiny.weights。完成後，用 Pi 的檔案管理員確認 `~/ba5077/chapters/ch38-yolo-tiny/yolov4-tiny.weights` 存在且大小不是 0。若 curl 回報 404，請核對網址；若無法開啟寫入的檔案，請先確認教材資料夾位置。

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch38-yolo-tiny/yolov4-tiny.weights" "https://github.com/AlexeyAB/darknet/releases/download/yolov4/yolov4-tiny.weights"
```

下載 coco.names。完成後，用 Pi 的檔案管理員確認 `~/ba5077/chapters/ch38-yolo-tiny/coco.names` 存在且大小不是 0。若 curl 回報 404，請核對網址；若無法開啟寫入的檔案，請先確認教材資料夾位置。

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch38-yolo-tiny/coco.names" "https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/coco.names"
```

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。如果沒有，依第 00 章選自己的 Python 執行檔，再按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開啟上方範例，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載的位置。

Shell 應印 detections: 3。指定素材的一次結果為 classes: ['banana', 'cup', 'apple'] 和 scores: [0.993, 0.991, 0.941]，最後一行是 saved: ch38-yolo-result.png。分數與順序可能隨套件版本改變。

程式只存圖，沒有預覽視窗。用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch38-yolo-tiny/ch38-yolo-result.png`（開頭的 `~` 換成自己的家目錄），確認三個標籤與圖中的物件位置對得上。每次執行會更新同名 PNG。

若顯示「找不到 objects-board.png」，請核對圖和 .py 的位置。若 FileNotFoundError 指向模型或名稱檔，依上方下載區塊補齊。若看到 Expected 80 class names in coco.names，重新下載指定的名稱檔。若 detections: 0，先恢復指定原圖與原門檻進行對照。

```python
from pathlib import Path

import cv2
import numpy as np

folder = Path.home() / 'ba5077' / 'chapters' / 'ch38-yolo-tiny'
image = cv2.imread(str(folder / 'objects-board.png'))
if image is None:
    raise RuntimeError('找不到 objects-board.png')
config = folder / 'yolov4-tiny.cfg'
weights = folder / 'yolov4-tiny.weights'
labels = folder / 'coco.names'
for model_file in (config, weights, labels):
    if not model_file.is_file():
        raise FileNotFoundError(model_file)
with labels.open(encoding='utf-8') as file:
    names = [line.strip() for line in file if line.strip()]
if len(names) != 80:
    raise RuntimeError('Expected 80 class names in coco.names')
net = cv2.dnn.readNetFromDarknet(str(config), str(weights))
blob = cv2.dnn.blobFromImage(image, 1/255, (416, 416), swapRB=True, crop=False)
net.setInput(blob)
outputs = net.forward(net.getUnconnectedOutLayersNames())
height, width = image.shape[:2]
boxes, scores, classes = [], [], []
for output in outputs:
    for row in output:
        class_scores = row[5:]
        class_id = int(np.argmax(class_scores))
        score = float(class_scores[class_id])
        if score < 0.4:
            continue
        center_x, center_y, w, h = row[:4] * [width, height, width, height]
        x, y = int(center_x-w/2), int(center_y-h/2)
        boxes.append([x, y, int(w), int(h)])
        scores.append(score)
        classes.append(class_id)
indices = cv2.dnn.NMSBoxes(boxes, scores, 0.4, 0.45)
selected = np.array(indices).reshape(-1).tolist() if len(indices) else []
for i in selected:
    x, y, w, h = boxes[i]
    cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.putText(image, names[classes[i]], (x, max(25, y-5)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
if not cv2.imwrite(str(folder / 'ch38-yolo-result.png'), image):
    raise RuntimeError('無法儲存結果')
print('detections:', len(selected))
print('classes:', [names[classes[i]] for i in selected])
print('scores:', [round(scores[i], 3) for i in selected])
print('saved: ch38-yolo-result.png')
```

設定檔描述模型結構，權重是模型計算的參數，名稱檔把類別編號換成英文。程式解讀候選框後，透過 NMS 把同一個物件上過度重疊的框合併到只留代表框。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 表示可以載入 OpenCV。 回 Thonny 核對右下角是否為同一個 Python。若終端機也找不到執行檔或 cv2，回第 11 章完成 aiot-cv，再試一次。

## 想把模型接到相機時

**前面成功即可跳過。** 只有課堂要看即時畫面才做這段。先完成第 13 章的相機檢查，關閉其他預覽。若使用既有物件圖，讓鏡頭看得到另一個實體螢幕上的圖片；單張圖練習可以直接讀檔。即時程式與本章三個模型檔放在一起。

在 Pi 桌面的 Thonny 確認右下角是 aiot-cv，從「File（檔案）→ Open（開啟）」開 `~/ba5077/chapters/ch38-yolo-tiny/detect_live.py`，再按綠色 Run（執行）鍵。[GitHub 檢視 detect_live.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch38-yolo-tiny/detect_live.py)

看到「YOLOv4-tiny live CPU」視窗和附標籤的方框後，先點視窗再按 q，或等待約 30 秒。Shell 會印 frames processed:、last frame labels: 和 elapsed seconds:。這段只看即時視窗，不會存檔。若最後一格沒有目標，last frame labels: [] 是可出現的結果；先讓畫面中央看得到物件再試。若報 No module named picamera2，回第 13 章核對環境和系統相機工具。

```python
from pathlib import Path
import time

import cv2
import numpy as np
from picamera2 import Picamera2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch38-yolo-tiny'
names = (folder / 'coco.names').read_text(encoding='utf-8').splitlines()
net = cv2.dnn.readNetFromDarknet(str(folder / 'yolov4-tiny.cfg'), str(folder / 'yolov4-tiny.weights'))
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)
camera = Picamera2()
frames = 0
last_labels = []
started = time.monotonic()
try:
    camera.configure(camera.create_preview_configuration(main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    while time.monotonic() - started < 30:
        frame = camera.capture_array()
        height, width = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (416, 416), swapRB=True, crop=False)
        net.setInput(blob)
        outputs = net.forward(net.getUnconnectedOutLayersNames())
        boxes, scores, classes = [], [], []
        for output in outputs:
            for row in output:
                class_id = int(np.argmax(row[5:]))
                score = float(row[5 + class_id])
                if score < 0.4:
                    continue
                center_x, center_y, w, h = row[:4] * [width, height, width, height]
                boxes.append([int(center_x - w / 2), int(center_y - h / 2), int(w), int(h)])
                scores.append(score)
                classes.append(class_id)
        indices = cv2.dnn.NMSBoxes(boxes, scores, 0.4, 0.45)
        selected = np.array(indices).reshape(-1).tolist() if len(indices) else []
        last_labels = [names[classes[i]] for i in selected]
        for i in selected:
            x, y, w, h = boxes[i]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f'{names[classes[i]]} {scores[i]:.2f}', (x, max(20, y - 5)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        frames += 1
        cv2.putText(frame, f'frame {frames}', (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow('YOLOv4-tiny live CPU', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.stop()
    camera.close()
    cv2.destroyAllWindows()
print('frames processed:', frames)
print('last frame labels:', last_labels)
print('elapsed seconds:', round(time.monotonic() - started, 1))
```

## 只缺主程式時

**前面成功即可跳過。** 若已有本課資料夾與素材，可在 Pi 的「終端機」只下載主程式：

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch38-yolo-tiny/detect_objects.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch38-yolo-tiny/detect_objects.py"
```

在「檔案管理員」開 `~/ba5077/chapters/ch38-yolo-tiny/detect_objects.py`，確認檔案已下載。同名檔可能被更新，先保留自己的練習。若收到 404，核對上方 GitHub 檢視連結和檔名。

**換你試試。** 用練習副本改變分數門檻，記下 detections: 與 classes:，再開圖確認哪個標籤先消失。
