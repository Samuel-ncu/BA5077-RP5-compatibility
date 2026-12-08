# 49｜MediaPipe 是什麼？建立環境與第一個範例

我們知道畫面裡有一隻手，但想在指尖畫點，還得知道指尖在哪裡。今天用 MediaPipe 的兩個現成模型，在教材圖上標出手和臉的位置。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用 `~/venvs/aiot-edge`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-edge/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。在 Thonny 執行前，確認右下角為 `aiot-edge`。若還在其他環境，點右下角選上面的直譯器，再按工具列的紅色停止鍵。

`~/ba5077/chapters/ch49-mediapipe-image/detect_image_landmarks.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch49-mediapipe-image/detect_image_landmarks.py)）。

## 各下載一個模型檔

沿用 [第 47 章](./47-%E8%BC%95%E9%87%8F%E6%A8%A1%E5%9E%8B%E5%85%A5%E9%96%80%EF%BC%9ATensorFlow%20Lite%EF%BC%8FLiteRT.md) 的 `aiot-edge`。手和臉各用一個模型，存到 `~/ba5077/models/`。若其中一個已下載，只做那個檔案的非空驗證，再處理另一個。

先下載手部特徵點模型。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/hand_landmarker.task" https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

下載完成再檢查是否非空。

```bash
test -s "$HOME/ba5077/models/hand_landmarker.task" && echo "hand_landmarker.task OK"
```

看到 `hand_landmarker.task OK` 即可。若沒有這行，確認 Pi 能上網並重下載。

再下載臉部特徵點模型。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/face_landmarker.task" https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
```

另做一次非空檢查。

```bash
test -s "$HOME/ba5077/models/face_landmarker.task" && echo "face_landmarker.task OK"
```

看到 `face_landmarker.task OK` 再開 Thonny。若沒有這行，先確認下載網址與檔名。

## 讓點出現在原圖上

開啟 `~/ba5077/教材/圖檔/facehand-board.png` 看一下要處理的畫面。這張是相機拍到螢幕上的 AI 生成虛構人物。在 Thonny 開啟 `detect_image_landmarks.py` 按 Run。

```python
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as tasks
from mediapipe.tasks.python import vision

repo = Path.home() / 'ba5077'
hand_path = repo / 'models' / 'hand_landmarker.task'
face_path = repo / 'models' / 'face_landmarker.task'
for path in (hand_path, face_path):
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(f'Missing task model: {path}')

image_path = repo / '教材' / '圖檔' / 'facehand-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')
rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
sample = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

hand_options = vision.HandLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(hand_path)), num_hands=2)
face_options = vision.FaceLandmarkerOptions(
    base_options=tasks.BaseOptions(model_asset_path=str(face_path)), num_faces=1)

with vision.HandLandmarker.create_from_options(hand_options) as detector:
    hands = detector.detect(sample).hand_landmarks
with vision.FaceLandmarker.create_from_options(face_options) as detector:
    faces = detector.detect(sample).face_landmarks

height, width = image.shape[:2]
for landmarks in faces:
    for point in landmarks:
        cv2.circle(image, (round(point.x * width), round(point.y * height)),
                   1, (255, 200, 0), -1)
for landmarks in hands:
    for point in landmarks:
        cv2.circle(image, (round(point.x * width), round(point.y * height)),
                   4, (0, 220, 255), -1)

output = repo / 'chapters' / 'ch49-mediapipe-image' / 'ch49-landmarks.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), image):
    raise OSError(f'Cannot save image: {output}')
print('hands:', len(hands), 'hand points:', [len(points) for points in hands])
print('faces:', len(faces), 'face points:', [len(points) for points in faces])
print('saved:', output.name)
```

Shell 有 `hands:`、`hand points:`、`faces:`、`face points:` 和 `saved: ch49-landmarks.png`。這張教材圖的核對字樣為 `hands: 1 hand points: [21]` 和 `faces: 1 face points: [478]`。換其他圖時，手和臉的數量會變。到「檔案管理員」雙擊 `~/ba5077/chapters/ch49-mediapipe-image/ch49-landmarks.png`，看手上黃點和臉上淺藍點的位置。程式不會開預覽視窗，重跑會更新同名 PNG。

MediaPipe Tasks 的 `detect()` 處理一張圖，回傳每個點接近 0～1 的座標。乘回圖片的寬、高，就能找到點在畫面裡的位置。相關輸出見 [Google 的 Hand Landmarker 文件](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) 與 [Face Landmarker 文件](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker)。

## 點沒出現時

若看到 `Missing task model:`，按 Shell 指出的檔名回前面做非空驗證。若找不到 `mediapipe` 或 `cv2`，先核對 Thonny 右下角並返回第 47 章的匯入檢查。有存圖但沒有點時，核對 Shell 記錄的手、臉數量，確認開到的素材是 `facehand-board.png`。

<!-- INSTRUCTOR_NOTE: 可補充用指尖位置當作畫面游標的示例 -->

## 把指尖的點找出來

前面成功即可跳過。想練習時，將手上的圓點半徑由 4 改成 2，再開輸出圖觀察。在圖上找拇指和食指的指尖，下一章會把這兩個點標上編號。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，用以下指令單獨補檔。下載後到「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch49-mediapipe-image/detect_image_landmarks.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch49-mediapipe-image/detect_image_landmarks.py"
```
