# 35｜找出臉在哪裡：Haar 臉部偵測

用 Haar 模型在教材圖上找臉，並拿全灰測試圖做一次無臉對照。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch35-haar/detect_face.py`
- [GitHub 檢視 detect_face.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch35-haar/detect_face.py)

先使用教材的生成素材對準圖。檔案來源為相機拍攝螢幕上的生成畫面。今天看臉的位置，不需真人出鏡。

- [facehand-board.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/facehand-board.png)：從 `~/ba5077/教材/圖檔/facehand-board.png` 複製到 `~/ba5077/chapters/ch35-haar/facehand-board.png`。

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若沒有，依第 00 章選自己的執行檔，然後按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開上方範例，再按綠色 Run（執行）鍵。找不到 .py 時，先確認 ba5077 下載位置。

先看 Shell 的 blank faces: 0，再找 faces found: 1、saved: True 和 Window open。點「Face detection」視窗後按任意鍵，或等約 60 秒，Shell 應印 Window closed。用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch35-haar/ch35-face-result.png`（開頭的 `~` 換成自己的家目錄），觀察綠框是否套在生成素材的人臉上。若沒有顯示視窗但已看到 saved: True，可從檔案管理員開圖驗收。執行前先保留已改過的結果，重跑會更新輸出。

若顯示 Cannot read image; check path，核對 facehand-board.png 是否在 .py 旁。若顯示 Cannot load Haar model，先依本章檢查 aiot-cv，確認是第 11 章安裝的 OpenCV。若使用其他自備圖片看到 faces found: 0，請先用教材圖與原參數重做對照。

```python
from pathlib import Path
import cv2
import numpy as np

folder = Path.home() / 'ba5077' / 'chapters' / 'ch35-haar'
image = cv2.imread(str(folder / 'facehand-board.png'))
if image is None:
    raise RuntimeError('Cannot read image; check path')
model = Path(cv2.data.haarcascades) / 'haarcascade_frontalface_default.xml'
cascade = cv2.CascadeClassifier(str(model))
if cascade.empty():
    raise RuntimeError('Cannot load Haar model')
blank = np.zeros((240, 320), dtype=np.uint8)
print('blank faces:', len(cascade.detectMultiScale(blank, 1.1, 5)))
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
for x, y, w, h in faces:
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 3)
print('faces found:', len(faces))
print('saved:', cv2.imwrite(str(folder / 'ch35-face-result.png'), image))
cv2.namedWindow('Face detection', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Face detection', 700, 400)
cv2.imshow('Face detection', image)
print('Window open', flush=True)
cv2.waitKey(60000)
cv2.destroyAllWindows()
print('Window closed')
```

Haar 模型找可能是臉的矩形區域。空白圖的檢查可以幫你發現明顯誤判，但一張正例和一張空白圖無法用來估算準確率。偵測結果只表示可能有臉的位置。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print(cv2.data.haarcascades)"
```

它應該印出 Haar 模型資料夾的完整路徑，結尾是 `venvs/aiot-cv/lib/python3.13/site-packages/cv2/data/`。若顯示 Cannot load Haar model，打開輸出的資料夾看看是否有 haarcascade_frontalface_default.xml，沒有時回第 11 章重新完成 aiot-cv。回 Thonny 對照同一個執行檔，按紅色停止鍵後再試。若終端機也找不到 cv2 或 Python，回第 11 章補做建置。

## 想只下載本章的程式

**前面成功即可跳過。** 若手邊已有輸入圖片、只缺程式，在 Pi「終端機」貼下方指令區塊：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch35-haar/detect_face.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch35-haar/detect_face.py"
```

在檔案管理員確認檔案已出現在 `~/ba5077/chapters/ch35-haar/detect_face.py`。把本課的輸入圖片放在同一個資料夾。若顯示 404，核對本課 GitHub 檢視連結與檔名。下載到同一位置會更新原有檔案，請先保留改過的練習。

**換你試試。** 在副本把 minNeighbors 從 5 改成 4，再比較有沒有多出綠框。觀察數字之外，也看框裡的內容。
