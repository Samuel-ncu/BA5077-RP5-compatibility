# 12｜一個綠色像素有多亮？

做一張只有六個像素的圖。把一格染綠，再讓 OpenCV 算出各格的灰階亮度。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機位置：~/ba5077/chapters/ch12-first-opencv/first_image.py
- 完整路徑範例：`~/ba5077/chapters/ch12-first-opencv/first_image.py`
- [GitHub 檢視 first_image.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch12-first-opencv/first_image.py)

沿用第 11 章的環境。這一章從 Shell 讀數字，不需要相機或圖片檔。

## 檢查工具是否就緒

**前面成功即可跳過。** 如果第 11 章的 aiot-cv 安裝成功，而且之前已確認本課所需套件可以匯入，直接到「在 Thonny 開啟範例」。若要確認工具，在 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 就可繼續。若顯示找不到 Python 執行檔，回第 11 章補做 aiot-cv 安裝。
若出現 No module named cv2，回第 11 章執行環境建置區塊，等安裝成功後再做這一格。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若看不到環境名稱，點右下角並依第 00 章選擇執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。從「File（檔案）→ Open（開啟）」選本課檔案。若在選檔視窗找不到，回第 00 章確認教材資料夾，或使用下方的單檔下載。開啟後按工具列的綠色 Run（執行）鍵。

先找 Shell 裡的 Hello, Pi! 和 Python 路徑。彩色陣列的尺寸是 (2, 3, 3)，灰階是 (2, 3)。第一列第二格應該是 150，其餘為 0。程式只印出數字，畫面無圖屬正常結果。

```python
import sys

import cv2
import numpy as np

print("Hello, Pi!", sys.executable)
image = np.zeros((2, 3, 3), dtype=np.uint8)
image[0, 1] = (0, 255, 0)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
print("彩色", image.shape, "灰階", gray.shape)
print(gray)
```

image[0, 1] 指第一列第二格。彩色圖的每格有藍、綠、紅三個數。cvtColor 把這三個數換成一個亮度值，圖的位置沒有變。

如果 Thonny 報 No module named cv2，先回到右下角核對執行檔，按工具列的紅色停止鍵重新啟動 Shell，再用「檢查工具是否就緒」確認套件。

<!-- INSTRUCTOR_NOTE -->

## 手邊只有單檔下載時

**前面成功即可跳過。** 若要在 Pi 的終端機單獨下載範例，可執行：

```bash
curl -fL -o "$HOME/first_image.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch12-first-opencv/first_image.py"
```

成功時，檔案管理員會在自己的資料夾顯示 first_image.py。可開啟 `~/first_image.py`。同名檔會被更新，請先保留自己改過的練習。若下載顯示 404，先核對完整網址，或按上方「GitHub 檢視」找同一個檔名。

**換你試試。** 把 (0, 255, 0) 改成 (255, 0, 0)，在練習副本裡執行一次，比較同一格的灰階亮度。
