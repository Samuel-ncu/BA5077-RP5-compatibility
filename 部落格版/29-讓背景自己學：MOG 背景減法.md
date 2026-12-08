# 29｜讓背景自己學：MOG 背景減法

讓固定鏡頭的短片逐格教程式認識背景。看最後一張遮罩哪些地方被當成前景。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch29-mog/subtract_background.py`
- [GitHub 檢視 subtract_background.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch29-mog/subtract_background.py)

在 Pi 的「檔案管理員」把 `~/ba5077/教材/練習素材/lesson16-camera.avi` 複製到 `~/ba5077/chapters/ch29-mog/lesson16-camera.avi`，和 .py 放在同一個資料夾。若手邊沒有完整教材，可從[教材檔 lesson16-camera.avi](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E7%B7%B4%E7%BF%92%E7%B4%A0%E6%9D%90/lesson16-camera.avi) 取得，保留檔名。 這是教材事先錄好的短片，直接讀檔即可。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若路徑不對，依第 00 章選自己的執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」打開 `~/ba5077/chapters/ch29-mog/subtract_background.py`，再按綠色 Run（執行）鍵。若找不到 .py，先確認教材下載位置。

Shell 應印 MOG created: True、frames processed: 12，另有 last mask nonzero pixels: 後的白色像素數，例如 last mask nonzero pixels: 3137。不同套件版本的細節可能不同。最後一行是 saved: ch29-mog.png。

這支程式只存圖，沒跳出預覽視窗屬正常。用 Pi 的「檔案管理員」按 Ctrl+L，貼上完整輸出路徑後按 Enter。重跑會更新同名圖，請先保留要比較的成果。 開 `~/ba5077/chapters/ch29-mog/ch29-mog.png`，左邊是最後一張影格，右邊是前景遮罩。若報「影片沒有可讀取的影格，請核對 lesson16-camera.avi」，用播放器確認影片可開，並核對是否在 .py 旁。若報「無法儲存結果圖」，先檢查資料夾的寫入權限。

```python
from pathlib import Path
import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch29-mog'

if not hasattr(cv2, 'bgsegm'):
    raise RuntimeError('目前 OpenCV 缺少 bgsegm，無法建立 MOG')
mog = cv2.bgsegm.createBackgroundSubtractorMOG()
video = cv2.VideoCapture(str(folder / 'lesson16-camera.avi'))
frames = 0
last_image = last_mask = None
try:
    while True:
        ok, image = video.read()
        if not ok:
            break
        last_mask = mog.apply(image)
        last_image = image
        frames += 1
finally:
    video.release()
if frames == 0:
    raise RuntimeError('影片沒有可讀取的影格，請核對 lesson16-camera.avi')
panels = cv2.hconcat([last_image, cv2.cvtColor(last_mask, cv2.COLOR_GRAY2BGR)])
if not cv2.imwrite(str(folder / 'ch29-mog.png'), panels):
    raise RuntimeError('無法儲存結果圖')
print('MOG created:', True)
print('frames processed:', frames)
print('last mask nonzero pixels:', cv2.countNonZero(last_mask))
print('saved: ch29-mog.png')
```

MOG 每讀一張就更新背景。右邊白色代表程式判成前景的位置，光線改變也可能被判成前景。MOG 用多張影格累積背景，和第 28 章只比較兩張圖的做法不同。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 如果看到 No module named cv2或「目前 OpenCV 缺少 bgsegm，無法建立 MOG」，在 Pi 的「終端機」執行下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print(hasattr(cv2, 'bgsegm'))"
```

看到 True 代表這個環境可以載入本課工具。回 Thonny 核對右下角路徑，按紅色停止鍵後重試。若找不到 Python 或 cv2，回第 11 章建置 aiot-cv。 若印 False，回第 11 章確認已用課程的 setup_cv.sh 裝好擴充套件。

## 只下載主程式時

**前面成功即可跳過。** 若手邊沒有教材資料夾，在 Pi 的「終端機」下載：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch29-mog/subtract_background.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch29-mog/subtract_background.py"
```

用檔案管理員確認自己的檔案，例如 `~/ba5077/chapters/ch29-mog/subtract_background.py`。若回傳 404，核對上面的 GitHub 檢視連結。這會更新同名檔，先保留自己的練習。若單獨下載，請把本章素材也放在同一個資料夾。

**換你試試。** 比較第 28 章影片差分結果與這一章的遮罩，指出一塊兩種方法判定不同的位置。
