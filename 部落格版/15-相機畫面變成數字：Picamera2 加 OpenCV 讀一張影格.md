# 15｜從彩色影格讀出中央亮度

把白紙放在鏡頭前，用程式讀它中央的亮度。再換深色紙，看看中央的數字怎麼變。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機位置：~/ba5077/chapters/ch15-camera-gray/read_frame.py
- 完整路徑範例：`~/ba5077/chapters/ch15-camera-gray/read_frame.py`
- [GitHub 檢視 read_frame.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch15-camera-gray/read_frame.py)

先確認第 13 章已取到影格，並關掉其他程式的相機預覽。把白紙放在鏡頭中央，保持光線與距離。

## 檢查工具是否就緒

**前面成功即可跳過。** 如果第 11 章的 aiot-cv 安裝成功，而且之前已確認本課所需套件可以匯入，直接到「在 Thonny 開啟範例」。若要確認工具，在 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; from picamera2 import Picamera2; print('OK')"
```

看到 OK 就可繼續。若顯示找不到 Python 執行檔，回第 11 章補做 aiot-cv 安裝。
若出現 No module named picamera2，先回第 00 章執行系統工具的安裝步驟，確認其中的 python3-picamera2 安裝完成，再跑第 11 章的建置區塊。不要用 Thonny 的套件管理畫面安裝相機套件。
若出現 No module named cv2，回第 11 章執行環境建置區塊，等安裝成功後再做這一格。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若看不到環境名稱，點右下角並依第 00 章選擇執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。從「File（檔案）→ Open（開啟）」選本課檔案。若在選檔視窗找不到，回第 00 章確認教材資料夾，或使用下方的單檔下載。開啟後按工具列的綠色 Run（執行）鍵。

Shell 會列出彩色 (240, 320, 3)、灰階 (240, 320)，以及 0～255 的中央亮度。其中 0 最暗，255 最亮。這支程式以數字為成果，畫面不會跳出圖片視窗。

```python
import cv2
from picamera2 import Picamera2

with Picamera2() as camera:
    config = camera.create_preview_configuration(main={"size": (320, 240), "format": "RGB888"})
    camera.configure(config)
    camera.start()
    frame = camera.capture_array()

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
print("彩色", frame.shape, "灰階", gray.shape)
print("中央像素亮度", gray[gray.shape[0] // 2, gray.shape[1] // 2])
```

Picamera2 的 RGB888 在這個陣列中以藍、綠、紅排列，因此選 COLOR_BGR2GRAY。灰階轉換保留每一格的位置，只把原本的三個顏色換成一個亮度值。

如果 Thonny 報 No module named picamera2，先回到右下角核對執行檔，按工具列的紅色停止鍵重新啟動 Shell，再用「檢查工具是否就緒」確認套件。

如果看到 Device or resource busy，關掉仍在運作的相機預覽，並用紅色停止鍵停掉先前的取像程式。若仍無法偵測相機，回第 13 章查清單。 若顯示 No module named cv2，也請依本章的匯入檢查回到第 11 章處理。

<!-- INSTRUCTOR_NOTE -->

## 手邊只有單檔下載時

**前面成功即可跳過。** 若要在 Pi 的終端機單獨下載範例，可執行：

```bash
curl -fL -o "$HOME/read_frame.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch15-camera-gray/read_frame.py"
```

成功時，檔案管理員會在自己的資料夾顯示 read_frame.py。可開啟 `~/read_frame.py`。同名檔會被更新，請先保留自己改過的練習。若下載顯示 404，先核對完整網址，或按上方「GitHub 檢視」找同一個檔名。

**換你試試。** 在相同位置把白紙換成深色紙，再按綠色執行鍵，比較兩次中央亮度。也留意相機的自動曝光可能縮小差距。
