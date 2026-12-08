# 16｜兩種取像路線：rpicam-vid 錄影與 Picamera2 擷取

先在 Pi 錄一段五秒的 MP4，再用 Thonny 讀回影格。主線從終端機錄影。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機範例：`~/ba5077/chapters/ch16-video-capture/read_video.py`
- [GitHub 檢視 read_video.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch16-video-capture/read_video.py)

先完成第 13 章的相機清單，並關掉其他預覽程式。在 Pi 桌面的「終端機」貼入錄影指令：

```bash
rpicam-vid -n -t 5000 --width 1280 --height 720 --framerate 30 --codec libav -o "$HOME/ch16-camera.mp4"
```

大約五秒後回到提示符號。-n 關閉預覽，沒有視窗屬正常。重跑會更新影片。若相機被占用，先關掉其他預覽或取像程式。找不到 rpicam-vid 時，回第 00 章確認 rpicam-apps 已裝好。

用 Pi 的「檔案管理員」按 Ctrl+L，貼上完整路徑，例如 `~/ch16-camera.mp4`，再按 Enter 開啟。如果找不到這個檔案，先確認錄影真的跑完。

## 在 Thonny 執行

確認 Pi 桌面的 Thonny 右下角已切到 aiot-cv。若路徑不對，點右下角，依第 00 章選自己的執行檔，再按紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」選上方範例，再按綠色 Run（執行）鍵。找不到範例時，先檢查 ba5077 的位置，或用本章下方的單檔下載。

Shell 應顯示 opened True 和大於 0 的 frames read，shape 類似 (720, 1280, 3)。實際影格數可能不同。這支程式只讀影格並印數字，不開視窗。若顯示 opened False 或讀到 0 張，先確認影片在自己的個人資料夾且能播放，再回到錄影區塊重錄。

```python
from pathlib import Path
import cv2

video = cv2.VideoCapture(str(Path.home() / "ch16-camera.mp4"))
print("opened", video.isOpened(), "fps", round(video.get(cv2.CAP_PROP_FPS), 2))
count = 0
shape = None
while True:
    ok, frame = video.read()
    if not ok:
        break
    count += 1
    shape = frame.shape
video.release()
print("frames read", count, "shape", shape)
```

VideoCapture 這次讀 MP4 檔。read 每次拿下一張影格，沒有下一張就停止。直接從 CSI 相機取像時，沿用第 13 章的 Picamera2。

<!-- INSTRUCTOR_NOTE -->

## 執行失敗時先檢查環境

**前面成功即可跳過。** 如果看到 No module named cv2，在 Pi 的「終端機」執行這個匯入檢查：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK，就回 Thonny 確認右下角選的是同一個環境。若找不到 Python 或 cv2，回第 11 章建置 aiot-cv 後重試。

## 想核對影片的播放長度

**前面成功即可跳過。** 如果老師需要影片欄位，而且 Pi 已有 ffprobe，在「終端機」執行：

```bash
ffprobe -v error -show_entries stream=width,height:format=duration -of default=nw=1 "$HOME/ch16-camera.mp4"
```

應看到 width=1280、height=720，duration 約 5 秒。若找不到 ffprobe，回到 Thonny 的讀回數字和播放器完成驗收即可。若 ffprobe 找不到 MP4，先核對影片檔名和個人資料夾。

## 想用 Picamera2 看限時預覽

**前面成功即可跳過。** 先等錄影結束。若想看取景，在 Thonny 右下角確認 aiot-cv，開啟 `~/ba5077/chapters/ch16-video-capture/preview_camera.py`，再按綠色執行鍵。[GitHub 檢視預覽程式](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch16-video-capture/preview_camera.py)

```python
from picamera2 import Picamera2, Preview
from time import sleep

camera = Picamera2()
try:
    camera.configure(camera.create_preview_configuration(main={'size': (640, 480)}))
    camera.start_preview(Preview.QTGL)
    camera.start()
    print('Preview started for 20 seconds', flush=True)
    sleep(20)
finally:
    camera.stop()
    camera.stop_preview()
    camera.close()
print('Camera closed')
```

看到 Preview started for 20 seconds 和畫面，結束時會印 Camera closed。若沒有畫面，從 Pi 桌面開 Thonny，關閉其他預覽。若顯示 No module named picamera2，按第 13 章檢查系統套件與直譯器。

## 想只下載主程式

**前面成功即可跳過。** 若還缺 .py，在 Pi 的「終端機」下載：

```bash
curl -fL -o "$HOME/read_video.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch16-video-capture/read_video.py"
```

用檔案管理員確認 `~/read_video.py`。若回傳 404，回上面的 GitHub 檢視核對檔名。這個區塊會更新同名檔，先保留自己的練習。

**換你試試。** 先保留原影片，再把錄影指令的 5000 改為 3000。錄完重跑讀回程式，比較影格總數。
