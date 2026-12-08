# 37｜改用神經網路找臉：OpenCV DNN

讓 OpenCV 用神經網路在教材圖上框出臉。先完成單張圖片的推論，再用輸出分數檢查方框。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整範例路徑：`~/ba5077/chapters/ch37-dnn/detect_face_dnn.py`
- [GitHub 檢視 detect_face_dnn.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch37-dnn/detect_face_dnn.py)

使用相機拍攝螢幕上的生成素材，延續第 35 章的輸入圖。在 Pi 的「檔案管理員」把 `~/ba5077/教材/圖檔/facehand-board.png` 複製到 `~/ba5077/chapters/ch37-dnn/facehand-board.png`，和 .py 放在一起。若只有程式單檔，可從[教材原圖 facehand-board.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/facehand-board.png) 下載，保留檔名並放到 .py 旁。其他帳號請改用自己的資料夾。

## 把模型檔放到程式旁

**前面成功即可跳過。** 若本課資料夾已經有下列完整檔案，直接到「在 Thonny 執行」。缺哪個檔才執行那一格。請先依第 00 章下載完整教材，讓 Pi 的資料夾已存在，再開啟「終端機」。如果同名檔不完整，先在檔案管理員將它改名，再重新下載。

下載 opencv_face_detector.pbtxt。完成後，用 Pi 的檔案管理員確認 `~/ba5077/chapters/ch37-dnn/opencv_face_detector.pbtxt` 存在且大小不是 0。若 curl 回報 404，請核對網址；若無法開啟寫入的檔案，請先確認教材資料夾位置。

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch37-dnn/opencv_face_detector.pbtxt" "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/opencv_face_detector.pbtxt"
```

下載 opencv_face_detector_uint8.pb。完成後，用 Pi 的檔案管理員確認 `~/ba5077/chapters/ch37-dnn/opencv_face_detector_uint8.pb` 存在且大小不是 0。若 curl 回報 404，請核對網址；若無法開啟寫入的檔案，請先確認教材資料夾位置。

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch37-dnn/opencv_face_detector_uint8.pb" "https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20180220_uint8/opencv_face_detector_uint8.pb"
```

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。如果沒有，依第 00 章選自己的 Python 執行檔，再按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開啟上方範例，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載的位置。

教材圖的一次輸出為 output shape: (1, 1, 200, 7)、faces above threshold: 1、confidence scores: [0.967]。最後一行應是 saved: ch37-dnn-result.png。分數可能隨模型或套件版本略有變動。

程式只存圖，沒有預覽視窗是正常結果。用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch37-dnn/ch37-dnn-result.png`（開頭的 `~` 換成自己的家目錄），確認綠框套在臉上。重跑會更新同名結果。

若顯示「找不到 facehand-board.png」，確認原圖和 .py 放在同一個資料夾。若出現 FileNotFoundError，依訊息中列出的路徑補下載模型檔。若報無法載入模型，先核對權重和文字設定兩個檔案都已完整下載。

```python
from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch37-dnn'
image = cv2.imread(str(folder / 'facehand-board.png'))
if image is None:
    raise RuntimeError('找不到 facehand-board.png')
weights = folder / 'opencv_face_detector_uint8.pb'
config = folder / 'opencv_face_detector.pbtxt'
for model_file in (weights, config):
    if not model_file.is_file():
        raise FileNotFoundError(model_file)
net = cv2.dnn.readNetFromTensorflow(str(weights), str(config))
blob = cv2.dnn.blobFromImage(image, 1.0, (300, 300), (104, 117, 123), swapRB=False, crop=False)
net.setInput(blob)
output = net.forward()
height, width = image.shape[:2]
scores = []
for detection in output[0, 0]:
    confidence = float(detection[2])
    if confidence < 0.5:
        continue
    x1, y1, x2, y2 = (detection[3:7] * [width, height, width, height]).astype(int)
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(width-1, x2), min(height-1, y2)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 3)
    scores.append(round(confidence, 3))
if not cv2.imwrite(str(folder / 'ch37-dnn-result.png'), image):
    raise RuntimeError('無法儲存結果')
print('output shape:', output.shape)
print('faces above threshold:', len(scores))
print('confidence scores:', scores)
print('saved: ch37-dnn-result.png')
```

blobFromImage 把圖整理成模型要求的大小與數值範圍。forward 會回傳候選框及分數。程式只畫分數達到 0.5 的框；分數可用來篩選候選，不能當作準確率。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 表示可以載入 OpenCV。 回 Thonny 核對右下角是否為同一個 Python。若終端機也找不到執行檔或 cv2，回第 11 章完成 aiot-cv，再試一次。

## 只缺主程式時

**前面成功即可跳過。** 若已有本課資料夾與素材，可在 Pi 的「終端機」只下載主程式：

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch37-dnn/detect_face_dnn.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch37-dnn/detect_face_dnn.py"
```

在「檔案管理員」開 `~/ba5077/chapters/ch37-dnn/detect_face_dnn.py`，確認檔案已下載。同名檔可能被更新，先保留自己的練習。若收到 404，核對上方 GitHub 檢視連結和檔名。

**換你試試。** 在副本把分數門檻從 0.5 調到 0.98，重跑後比較 faces above threshold: 和結果圖。
