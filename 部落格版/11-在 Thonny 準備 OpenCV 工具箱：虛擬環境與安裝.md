# 11｜用綠色圓圈檢查 OpenCV

這次讓 Pi 畫一個綠圈，存成圖片。打開圖片後，就能確認 OpenCV 能畫圖和存檔。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。 在選檔視窗要貼完整路徑時，把開頭的 `~` 換成剛才顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機位置：~/ba5077/chapters/ch11-opencv-env/draw_circle.py
- 完整路徑範例：`~/ba5077/chapters/ch11-opencv-env/draw_circle.py`
- [GitHub 檢視 draw_circle.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch11-opencv-env/draw_circle.py)

先做第 00 章的系統工具安裝。已設好 aiot-cv 的同學直接到下方「檢查工具是否就緒」。如果還沒有這個環境，在 Pi 桌面「終端機」貼上：

```bash
bash ~/ba5077/scripts/setup_cv.sh
```

成功時最後一行是自己的 Python 路徑，例如 `~/venvs/aiot-cv/bin/python`。若顯示找不到腳本，先回第 00 章確認教材下載在 ~/ba5077。

## 檢查工具是否就緒

**前面成功即可跳過。** 如果第 11 章的 aiot-cv 安裝成功，而且之前已確認本課所需套件可以匯入，直接到「在 Thonny 開啟範例」。若要確認工具，在 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 就可繼續。若顯示找不到 Python 執行檔，回第 11 章補做 aiot-cv 安裝。
若出現 No module named cv2，回第 11 章執行環境建置區塊，等安裝成功後再做這一格。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若看不到環境名稱，點右下角並依第 00 章選擇執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。從「File（檔案）→ Open（開啟）」選本課檔案。若在選檔視窗找不到，回第 00 章確認教材資料夾，或使用下方的單檔下載。開啟後按工具列的綠色 Run（執行）鍵。

Shell 會先印 OpenCV 版本，再印圖片路徑，例如 `~/aiot-circle.png`。程式存檔後就結束。打開 Pi 的「檔案管理員」，按 Ctrl+L，貼上 Shell 印出的檔案路徑後按 Enter，看到黑底綠圈就完成。再執行會更新同名圖片。若看到 OSError，先用檔案管理員確認自己的資料夾可寫入，且 aiot-circle.png 不是資料夾。若 Shell 有印路徑卻沒看到圖，先用檔案管理員開圖。遠端 Windows 檔案管理員找不到這個 Pi 路徑。

```python
from pathlib import Path

import cv2
import numpy as np

canvas = np.zeros((180, 320, 3), dtype=np.uint8)
cv2.circle(canvas, (160, 90), 45, (0, 255, 0), 3)
output = Path.home() / "aiot-circle.png"
if not cv2.imwrite(str(output), canvas):
    raise OSError(output)
print(cv2.__version__, output)
```

畫布先寫高 180，再寫寬 320。圓心用 (x, y) 定位，(160, 90) 是中間。顏色依藍、綠、紅排列，這裡只把綠色設為 255。

如果 Thonny 報 No module named cv2，先回到右下角核對執行檔，按工具列的紅色停止鍵重新啟動 Shell，再用「檢查工具是否就緒」確認套件。

<!-- INSTRUCTOR_NOTE -->

## 手邊只有單檔下載時

**前面成功即可跳過。** 若要在 Pi 的終端機單獨下載範例，可執行：

```bash
curl -fL -o "$HOME/draw_circle.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch11-opencv-env/draw_circle.py"
```

成功時，檔案管理員會在自己的資料夾顯示 draw_circle.py。可開啟 `~/draw_circle.py`。同名檔會被更新，請先保留自己改過的練習。若下載顯示 404，先核對完整網址，或按上方「GitHub 檢視」找同一個檔名。

**換你試試。** 先在檔案管理員複製第一張圖，另存為 `~/aiot-circle-first.png`。把半徑 45 改為 70，將程式存為練習副本再執行，比較兩張圖裡圓圈到上緣的距離。
