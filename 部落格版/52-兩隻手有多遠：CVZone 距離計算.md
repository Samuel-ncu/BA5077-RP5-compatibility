# 52｜兩隻手有多遠：CVZone 距離計算

食指尖要碰到了嗎？今天先用教材圖做一對鏡像的手，再叫 CVZone 算兩根食指尖在圖上相距幾個像素。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

確認右下角為 `aiot-edge`。選自己的直譯器，再按工具列的紅色停止鍵，讓下方 Shell 使用選好的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-edge/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

- `~/ba5077/chapters/ch52-hand-distance/measure_hands.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch52-hand-distance/measure_hands.py)）。

## 先確定兩個點從同一張圖來

使用 [第 49 章](./49-MediaPipe%20%E6%98%AF%E4%BB%80%E9%BA%BC%EF%BC%9F%E5%BB%BA%E7%AB%8B%E7%92%B0%E5%A2%83%E8%88%87%E7%AC%AC%E4%B8%80%E5%80%8B%E7%AF%84%E4%BE%8B.md) 的 `~/ba5077/models/hand_landmarker.task`。模型若缺少，回第 49 章只下載手部模型並驗證非空。到「檔案管理員」雙擊 `~/ba5077/教材/圖檔/facehand-board.png`，確認有完整手掌。程式會從相機拍下的 AI 生成素材裁出一隻手，複製並左右翻轉，拼成練習圖，無需相機。

在 Thonny 開啟 `measure_hands.py` 按 Run。

```python
from pathlib import Path

import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector

repo = Path.home() / 'ba5077'
model = repo / 'models' / 'hand_landmarker.task'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing task model: {model}')


class LocalHandDetector(HandDetector):
    # CVZone 2.0 從這個路徑讀取已下載的模型。
    MODEL_NAME = str(model)


image_path = repo / '教材' / '圖檔' / 'facehand-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None or image.shape[0] < 650 or image.shape[1] < 1100:
    raise ValueError(f'Cannot read or crop image: {image_path}')
hand = image[100:650, 720:1100]
pair = np.hstack((cv2.flip(hand, 1), hand))

detector = LocalHandDetector(staticMode=True, maxHands=2)
try:
    hands, annotated = detector.findHands(pair, draw=True, flipType=False)
    print('hands:', len(hands), 'hand points:', [len(hand['lmList']) for hand in hands])
    if len(hands) == 2:
        first = hands[0]['lmList'][8][:2]
        second = hands[1]['lmList'][8][:2]
        distance, _, annotated = detector.findDistance(first, second, annotated)
        print('distance pixels:', round(distance, 2))
    else:
        print('distance unavailable: need exactly two hands')
finally:
    detector.detector.close()

output = repo / 'chapters' / 'ch52-hand-distance' / 'ch52-hand-distance.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), annotated):
    raise OSError(f'Cannot save image: {output}')
print('saved:', output.name)
```

Shell 應看到 `hands: 2 hand points: [21, 21]`、以 `distance pixels:` 開頭的一行（例如 `distance pixels: 228.0`），以及 `saved: ch52-hand-distance.png`。程式只存圖，沒有預覽視窗。雙擊 `~/ba5077/chapters/ch52-hand-distance/ch52-hand-distance.png`，確認紫紅線接在兩側的食指尖。重跑會更新同名 PNG。

第 50 章看過編號 `8` 是食指尖。程序取兩個 `8` 的像素座標，再用 `findDistance()` 計算兩點間的直線距離。這裡量的是圖上的像素。同一雙手離鏡頭越近，像素距離可能越大。換算成公分前，需要參考物與一致的拍攝位置。

## 只找到一隻手時

若顯示 `distance unavailable: need exactly two hands`，請確認開的是原教材圖並保留原裁切範圍。若出現 `Missing task model:`，回第 49 章做非空驗證。若出現 `No module named 'cvzone'`，確認右下角為 `aiot-edge`，並依第 47 章重跑標準環境安裝。

<!-- INSTRUCTOR_NOTE: 可請學生舉一個像素距離不能直接換算公分的例子 -->

## 只改一個測量點

前面成功即可跳過。想多練習時，把兩行取第 8 點改成取第 4 點，先猜線會移到哪裡，再重跑核對輸出圖和 `distance pixels:`。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，只執行對應檔名的下載指令。完成後用「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

下載 `measure_hands.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch52-hand-distance/measure_hands.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch52-hand-distance/measure_hands.py"
```
