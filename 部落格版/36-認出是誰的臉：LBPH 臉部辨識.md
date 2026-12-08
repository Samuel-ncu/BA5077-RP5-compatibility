# 36｜用生成素材走一遍 LBPH 臉部辨識

在同一張生成素材上，練習從裁臉到回報標籤。今天用已知輸入確認流程接得起來。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整範例路徑：`~/ba5077/chapters/ch36-lbph/lbph_demo.py`
- [GitHub 檢視 lbph_demo.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch36-lbph/lbph_demo.py)

用相機拍攝螢幕生成畫面的既有教材圖，保留它原來的尺寸。在 Pi 的「檔案管理員」把 `~/ba5077/教材/圖檔/facehand-board.png` 複製到 `~/ba5077/chapters/ch36-lbph/facehand-board.png`，和 .py 放在一起。若只有程式單檔，可從[教材原圖 facehand-board.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/facehand-board.png) 下載，保留檔名並放到 .py 旁。其他帳號請改用自己的資料夾。

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。如果沒有，依第 00 章選自己的 Python 執行檔，再按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開啟上方範例，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載的位置。

在 Shell 找 face candidates: 1、training images: 1、predicted label: 0、distance: 0.0 和 saved: ch36-training-face.png。出現 Window open 時，點一下「Training face」視窗再按任意鍵，或等約 60 秒，直到印出 Window closed。

用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch36-lbph/ch36-training-face.png`（開頭的 `~` 換成自己的家目錄），應看到裁出的 100×100 灰階臉部區域。若已印 saved: ch36-training-face.png 但看不到視窗，可以直接開檔。重跑會更新同名輸出。

若顯示 Cannot read image，核對 facehand-board.png 和 .py 是否放在一起。若顯示 Expected one face in the practice image，恢復教材原圖；若顯示 Cannot load Haar model，先回第 11 章確認課程版 OpenCV 安裝完成。

```python
from pathlib import Path
import cv2
import numpy as np

folder = Path.home() / 'ba5077' / 'chapters' / 'ch36-lbph'
image = cv2.imread(str(folder / 'facehand-board.png'))
if image is None:
    raise RuntimeError('Cannot read image')
model = Path(cv2.data.haarcascades) / 'haarcascade_frontalface_default.xml'
cascade = cv2.CascadeClassifier(str(model))
if cascade.empty():
    raise RuntimeError('Cannot load Haar model')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
print('face candidates:', len(faces))
if len(faces) != 1:
    raise RuntimeError('Expected one face in the practice image')
x, y, w, h = faces[0]
face = cv2.resize(gray[y:y+h, x:x+w], (100, 100))
if not hasattr(getattr(cv2, 'face', None), 'LBPHFaceRecognizer_create'):
    raise RuntimeError('OpenCV LBPH is unavailable in aiot-cv')
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train([face], np.array([0], dtype=np.int32))
label, distance = recognizer.predict(face)
print('training images:', 1)
print('predicted label:', label)
print('distance:', round(distance, 4))
output = folder / 'ch36-training-face.png'
if not cv2.imwrite(str(output), face):
    raise OSError('Cannot save ch36-training-face.png')
print('saved:', output.name)
cv2.imshow('Training face', face)
print('Window open', flush=True)
cv2.waitKey(60000)
cv2.destroyAllWindows()
print('Window closed')
```

先用 Haar 找臉，再裁成同樣大小。LBPH 比較裁圖內的局部紋理。這回用同一張裁圖訓練和預測，0 是範例自己編的標籤，距離 0.0 只反映同圖測試，不能推論換一張圖的辨識表現。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2 或 OpenCV LBPH is unavailable in aiot-cv，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print(hasattr(getattr(cv2, 'face', None), 'LBPHFaceRecognizer_create'))"
```

看到 True 表示可以建立 LBPH；若印 False，回第 11 章使用課程的擴充版 OpenCV。 回 Thonny 核對右下角是否為同一個 Python。若終端機也找不到執行檔或 cv2，回第 11 章完成 aiot-cv，再試一次。

## 只缺主程式時

**前面成功即可跳過。** 若已有本課資料夾與素材，可在 Pi 的「終端機」只下載主程式：

```bash
curl -fL --remove-on-error -o "$HOME/ba5077/chapters/ch36-lbph/lbph_demo.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch36-lbph/lbph_demo.py"
```

在「檔案管理員」開 `~/ba5077/chapters/ch36-lbph/lbph_demo.py`，確認檔案已下載。同名檔可能被更新，先保留自己的練習。若收到 404，核對上方 GitHub 檢視連結和檔名。

**換你試試。** 改用練習副本，把訓練標籤從 0 改成 7，觀察 predicted label: 的輸出。畫面內容和訓練材料都沿用同一張生成圖片。
