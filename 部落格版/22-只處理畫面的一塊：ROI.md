# 22｜只處理畫面的一塊：ROI

今天只把畫布的一塊改成綠色。先用程式產生一張小圖，完成後再決定要不要用照片或相機。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch22-roi/color_roi.py`
- [GitHub 檢視 color_roi.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch22-roi/color_roi.py)

主線不用相機和輸入檔。先看程式如何圈出一塊固定的長方形。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若沒選好，依第 00 章選自己的執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開啟範例，再按綠色 Run（執行）鍵。找不到程式時請確認教材資料夾位置。

Shell 應印 image (240, 320, 3) 和 ROI (80, 100, 3)。這裡只存圖，不會跳出視窗。用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch22-roi/ch22-roi.png`（開頭的 `~` 換成自己的家目錄），應看到黑底綠色長方形。若報 image save failed，先確認 .py 所在資料夾可寫、有空間。再次執行會更新同名圖檔。

```python
from pathlib import Path
import numpy as np
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch22-roi'
image = np.zeros((240, 320, 3), dtype=np.uint8)
roi = image[30:110, 50:150]
roi[:] = (0, 255, 0)
if not cv2.imwrite(str(folder / 'ch22-roi.png'), image):
    raise RuntimeError('image save failed')
print('image', image.shape)
print('ROI', roi.shape)
```

ROI 就是你指定要處理的那一塊。切片先寫上下的 y，再寫左右的 x。上界不包含在內，30 到 110 共有 80 列。直接改這塊會連原畫布一起變，若要獨立修改就先 copy。

<!-- INSTRUCTOR_NOTE -->

## 匯入 OpenCV 失敗時

**前面成功即可跳過。** 如果顯示 No module named cv2，先看 Thonny 右下角。再到 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK，就回 Thonny 核對選到同一個 Python、按紅色停止鍵後重試。若終端機也找不到 cv2 或 Python 執行檔，回第 11 章補做建置。

## 想從教材照片切出一塊

**前面成功即可跳過。** 在 Pi 的「檔案管理員」將 `~/ba5077/教材/圖檔/objects-board.png` 複製到 `~/ba5077/chapters/ch22-roi/objects-board.png`，和本段的 .py 放一起。若手邊只有單檔，從[教材原圖 objects-board.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/objects-board.png) 取得圖，保留檔名。

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。用「File（檔案）→ Open（開啟）」開啟 `~/ba5077/chapters/ch22-roi/crop_photo.py`，再按工具列的綠色 Run（執行）鍵。[GitHub 檢視 crop_photo.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch22-roi/crop_photo.py)

成功時 Shell 印 image shape: (675, 1200, 3)、ROI shape: (305, 240, 3) 和 saved: ch22-photo-roi.png, ch22-photo-marked.png。沒有預覽。按 Ctrl+L，依序貼上 `~/ba5077/chapters/ch22-roi/ch22-photo-roi.png` 和 `~/ba5077/chapters/ch22-roi/ch22-photo-marked.png`（開頭的 `~` 都換成自己的家目錄），比對裁圖和綠框位置。若出現找不到 objects-board.png，先核對圖與 .py 在同一資料夾。若 ROI 為空，先用原圖和原座標。重跑會更新兩個輸出檔。

```python
from pathlib import Path
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch22-roi'

image = cv2.imread(str(folder / 'objects-board.png'))
if image is None:
    raise RuntimeError('找不到 objects-board.png')
# 固定座標只適用本次 1200 x 675 圖片，換圖時需重新選取。
x1, y1, x2, y2 = 150, 185, 390, 490
roi = image[y1:y2, x1:x2].copy()
if roi.size == 0:
    raise RuntimeError('ROI 為空，請檢查座標')
marked = image.copy()
cv2.rectangle(marked, (x1, y1), (x2-1, y2-1), (0, 255, 0), 3)
if not cv2.imwrite(str(folder / 'ch22-photo-roi.png'), roi) or not cv2.imwrite(str(folder / 'ch22-photo-marked.png'), marked):
    raise RuntimeError('圖片儲存失敗')
print('image shape:', image.shape)
print('ROI shape:', roi.shape)
print('saved: ch22-photo-roi.png, ch22-photo-marked.png')
```

## 想看相機的固定取景框

**前面成功即可跳過。** 先完成第 13 章相機檢查並關掉其他預覽。把鏡頭對準課堂素材。

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。用「File（檔案）→ Open（開啟）」開啟 `~/ba5077/chapters/ch22-roi/live_roi.py`，再按工具列的綠色 Run（執行）鍵。[GitHub 檢視 live_roi.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch22-roi/live_roi.py)

開啟「Live camera with ROI」與「Live ROI」兩視窗。第一張應印 frame: (480, 640, 3) ROI: (240, 320, 3)，按 q 或等最多約 120 秒，結束時印 frames: 和實際總數。這段不會存圖。若報 No module named picamera2，回第 13 章核對安裝與直譯器。若報相機忙碌，關掉其他預覽後重試。按 q 前要先點取景視窗。

```python
import time
import cv2
from picamera2 import Picamera2

camera = Picamera2()
count = 0
try:
    camera.configure(camera.create_preview_configuration(main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    start = time.monotonic()
    while time.monotonic() - start < 120:
        frame = camera.capture_array()
        roi = frame[120:360, 160:480].copy()
        cv2.rectangle(frame, (160, 120), (479, 359), (0, 255, 0), 2)
        cv2.imshow('Live camera with ROI', frame)
        cv2.imshow('Live ROI', roi)
        count += 1
        if count == 1:
            print('frame:', frame.shape, 'ROI:', roi.shape, flush=True)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.stop()
    camera.close()
    cv2.destroyAllWindows()
    print('frames:', count, flush=True)
```

## 只下載主程式時

**前面成功即可跳過。** 若沒有完整教材資料夾，在 Pi「終端機」下載：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch22-roi/color_roi.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch22-roi/color_roi.py"
```

用檔案管理員確認 `~/ba5077/chapters/ch22-roi/color_roi.py`。同名檔會更新，先保留自己的練習。若下載顯示 404，核對上面的 GitHub 檢視連結。

**換你試試。** 把切片的起點 y 從 30 改為 40，比較 Shell 印出的 ROI 高度和存下的方塊。
