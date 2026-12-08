# 27｜跟著顏色走：HSV 紅色偵測與框選

讓 Pi 框住鏡頭裡會動的紅色目標。你會同時看到相機畫面和程式挑出的紅色區域。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch27-hsv/track_red.py`
- [GitHub 檢視 track_red.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch27-hsv/track_red.py)

先完成第 13 章的相機清單並關閉其他取像程式。在 Pi 桌面或第 06 章已連上的完整遠端桌面操作。先讓鏡頭拍到一個夠大的紅色物件，例如紅色杯子，明亮背景下慢慢移動。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若路徑不對，依第 00 章選自己的執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」打開 `~/ba5077/chapters/ch27-hsv/track_red.py`，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載位置。

「Ch27 red tracking (press q to stop)」視窗左邊應有相機畫面、紅色目標上的綠框與藍色中心點，右邊黑底上的白色是程式選中的區域。點視窗後按 q 會印 stopped by q，或等約 20 秒看到 stopped by time limit。

Shell 會印 frames:、seconds:、fps: 和 red detections:。有拍到目標時，red detections: 後應是大於 0 的數字，接著還有 first centers:、last centers: 和 x range:。移動路線不同，數字會變。看到 saved: ch27-red-track.png 後，用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch27-hsv/ch27-red-track.png`（開頭的 `~` 換成自己的家目錄）。這張圖記錄停止前最後一格，重跑會更新同名輸出。

若 red detections: 0，先讓紅色目標留在相機中央、增加光線，再看右半是否出現白色。若相機被占用，先關掉別的預覽再試。若報「沒有取得影格」，先回第 13 章確認程序能擷取一張影格。若報「無法儲存紅色追蹤結果」，確認程式資料夾可寫。

```python
from pathlib import Path
import time

import cv2
import numpy as np
from picamera2 import Picamera2

MAX_SECONDS = 20          # 最多執行幾秒
SIZE = (640, 480)         # 相機影像寬、高
MIN_AREA = 500            # 小於這個面積（像素）的紅色區塊當作雜訊

# 紅色在 HSV 的色相（H）橫跨 0 和 179 兩端，所以要用兩段範圍再合併
LOWER_RED_1, UPPER_RED_1 = (0, 120, 80), (10, 255, 255)
LOWER_RED_2, UPPER_RED_2 = (170, 120, 80), (179, 255, 255)

folder = Path.home() / 'ba5077' / 'chapters' / 'ch27-hsv'
result_path = folder / "ch27-red-track.png"

camera = Picamera2()
camera.configure(camera.create_preview_configuration(main={"size": SIZE, "format": "RGB888"}))
camera.start()
time.sleep(1)             # 讓相機先調好曝光

frames = 0
centers = []              # 每張偵測到的中心 (x, y)
trail = []                # 最近 30 個中心，用來畫移動軌跡
last_view = None
stopped_by = "time limit"
start = time.monotonic()
try:
    while time.monotonic() - start < MAX_SECONDS:
        frame = camera.capture_array()          # 這個設定下的陣列是 OpenCV 用的 BGR 順序
        frames += 1
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, LOWER_RED_1, UPPER_RED_1) | cv2.inRange(hsv, LOWER_RED_2, UPPER_RED_2)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        big = [c for c in contours if cv2.contourArea(c) > MIN_AREA]
        if big:
            x, y, w, h = cv2.boundingRect(max(big, key=cv2.contourArea))
            center = (x + w // 2, y + h // 2)
            centers.append(center)
            trail = (trail + [center])[-30:]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(frame, center, 5, (255, 0, 0), -1)
            cv2.putText(frame, f"center {center}", (x, max(20, y - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        for a, b in zip(trail, trail[1:]):
            cv2.line(frame, a, b, (255, 0, 255), 2)
        cv2.putText(frame, f"frame {frames}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        last_view = cv2.hconcat([frame, cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)])
        cv2.imshow("Ch27 red tracking (press q to stop)", last_view)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            stopped_by = "q"
            break
finally:
    seconds = time.monotonic() - start
    camera.stop()
    camera.close()
    cv2.destroyAllWindows()

if last_view is None:
    raise RuntimeError("沒有取得影格")
if not cv2.imwrite(str(result_path), last_view):
    raise RuntimeError("無法儲存紅色追蹤結果")
print("stopped by", stopped_by)
print("frames:", frames, "seconds:", round(seconds, 1), "fps:", round(frames / seconds, 1))
print("red detections:", len(centers))
if centers:
    xs = [c[0] for c in centers]
    print("first centers:", centers[:3])
    print("last centers:", centers[-3:])
    print("x range:", min(xs), "to", max(xs))
print("saved:", result_path.name)
```

紅色在色相刻度的頭尾都會出現，所以程式合併兩段範圍。遮罩的白色畫出符合範圍的像素，綠框則包住最大的合格區塊。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 如果看到 No module named cv2或 No module named picamera2，在 Pi 的「終端機」執行下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; from picamera2 import Picamera2; print('OK')"
```

看到 OK 代表這個環境可以載入本課工具。回 Thonny 核對右下角路徑，按紅色停止鍵後重試。若找不到 Python 或 cv2，回第 11 章建置 aiot-cv。 若缺 picamera2，先依第 00 章裝好 python3-picamera2，再回第 11 章建置環境。若有數字卻沒看到預覽，檢查 Pi 桌面是否有被蓋住的視窗；無法開啟畫面時換到 Pi 的本機或完整遠端桌面。

## 想用螢幕播放紅色目標

**前面成功即可跳過。** 若手邊沒有紅色物件，可改用現有測試頁。在鏡頭看得到的另一個實體螢幕開啟 [RP5 相機測試頁](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/%E6%95%99%E6%9D%90/%E7%B7%B4%E7%BF%92%E7%B4%A0%E6%9D%90/RP5%E7%9B%B8%E6%A9%9F%E6%B8%AC%E8%A9%A6.html)。先下載 HTML，再用 Chrome 或其他瀏覽器開啟；student 也可從教材的 `~/ba5077/教材/練習素材/RP5相機測試.html` 開啟。選「畫面」的「移動追蹤」，再按「全螢幕」，讓相機取景中央拍到紅色圓形。若預覽仍看不到圓形，先調整播放螢幕的位置。

## 只下載主程式時

**前面成功即可跳過。** 若手邊沒有教材資料夾，在 Pi 的「終端機」下載：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch27-hsv/track_red.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch27-hsv/track_red.py"
```

用檔案管理員確認自己的檔案，例如 `~/ba5077/chapters/ch27-hsv/track_red.py`。若回傳 404，核對上面的 GitHub 檢視連結。這會更新同名檔，先保留自己的練習。

**換你試試。** 讓紅色杯子從左移到右，停下後比較 first centers: 和 last centers: 的 x 數字。
