# 30｜框住一個目標一路跟：CSRT 追蹤器

從短片第一格給 CSRT 一個框，看看它後續能不能跟住圓形。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch30-csrt/track_video.py`
- [GitHub 檢視 track_video.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch30-csrt/track_video.py)

在 Pi 的「檔案管理員」把 `~/ba5077/教材/練習素材/lesson16-camera.avi` 複製到 `~/ba5077/chapters/ch30-csrt/lesson16-camera.avi`，和 .py 放在同一個資料夾。若手邊沒有完整教材，可從[教材檔 lesson16-camera.avi](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E7%B7%B4%E7%BF%92%E7%B4%A0%E6%9D%90/lesson16-camera.avi) 取得，保留檔名。 這段只處理已存影片。第一個框是專為這支影片挑的，先保留其座標。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若路徑不對，依第 00 章選自己的執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」打開 `~/ba5077/chapters/ch30-csrt/track_video.py`，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載位置。

Shell 先印 frames read: 12，接著用 successful updates: 顯示成功次數與更新總數。在教材短片且追蹤成功時可看到 successful updates: 11 / 11。first update: 和 last update: 會列出回報結果及框的位置，最後一行應是 saved: ch30-csrt.png。

這支程式只存圖，沒跳出預覽視窗屬正常。用 Pi 的「檔案管理員」按 Ctrl+L，貼上完整輸出路徑後按 Enter。重跑會更新同名圖，請先保留要比較的成果。 開 `~/ba5077/chapters/ch30-csrt/ch30-csrt.png`，核對第 1、4、8、12 格的綠框有沒有跟著圓形。成功次數只代表追蹤器有回傳位置，還要靠圖判斷是否框得準。若出現 Cannot read lesson16-camera.avi，確認同名影片和程式放一起；若出現 Could not collect all four tracking panels，先恢復教材原影片與初始框再試。

```python
from pathlib import Path
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch30-csrt'
video = cv2.VideoCapture(str(folder / 'lesson16-camera.avi'))
ok, frame = video.read()
if not ok:
    video.release()
    raise RuntimeError('Cannot read lesson16-camera.avi')

# This box is for frame 1 of the supplied video only: x, y, width, height.
initial_box = (218, 127, 82, 88)
if not hasattr(cv2, 'TrackerCSRT_create'):
    video.release()
    raise RuntimeError('目前 OpenCV 缺少 TrackerCSRT_create')
tracker = cv2.TrackerCSRT_create()
tracker.init(frame, initial_box)
frames = 1
results = []
panels = []

def panel(image, box, number):
    image = image.copy()
    x, y, w, h = (int(value) for value in box)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(image, str(number), (20, 65), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 0), 2)
    return image

panels.append(panel(frame, initial_box, frames))
try:
    while True:
        ok, frame = video.read()
        if not ok:
            break
        frames += 1
        found, box = tracker.update(frame)
        box = tuple(int(value) for value in box)
        results.append((bool(found), box))
        if frames in (4, 8, 12) and found:
            panels.append(panel(frame, box, frames))
finally:
    video.release()

if len(panels) != 4:
    raise RuntimeError('Could not collect all four tracking panels')
output = folder / 'ch30-csrt.png'
if not cv2.imwrite(str(output), cv2.vconcat([cv2.hconcat(panels[:2]), cv2.hconcat(panels[2:])])):
    raise RuntimeError('Could not save tracking result')
print('frames read:', frames)
print('successful updates:', sum(found for found, _ in results), '/', len(results))
print('first update:', results[0])
print('last update:', results[-1])
print('saved:', output.name)
```

第一格用 (x, y, 寬, 高) 指出要追蹤的區塊。後面每格用 update 估計框的新位置。若換影片，應重新從第一格找目標的位置。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 如果看到 No module named cv2或「目前 OpenCV 缺少 TrackerCSRT_create」，在 Pi 的「終端機」執行下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print(hasattr(cv2, 'TrackerCSRT_create'))"
```

看到 True 代表這個環境可以載入本課工具。回 Thonny 核對右下角路徑，按紅色停止鍵後重試。若找不到 Python 或 cv2，回第 11 章建置 aiot-cv。 若印 False，回第 11 章確認已用課程的 setup_cv.sh 裝好擴充套件。

## 只下載主程式時

**前面成功即可跳過。** 若手邊沒有教材資料夾，在 Pi 的「終端機」下載：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch30-csrt/track_video.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch30-csrt/track_video.py"
```

用檔案管理員確認自己的檔案，例如 `~/ba5077/chapters/ch30-csrt/track_video.py`。若回傳 404，核對上面的 GitHub 檢視連結。這會更新同名檔，先保留自己的練習。若單獨下載，請把本章素材也放在同一個資料夾。

**換你試試。** 在練習副本讓初始框的 x 增加 5，再比對四格圖裡的綠框有沒有偏向一側。
