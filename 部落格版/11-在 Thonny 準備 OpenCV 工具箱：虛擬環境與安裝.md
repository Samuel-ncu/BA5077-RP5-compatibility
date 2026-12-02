# 11｜用綠色圓圈檢查 OpenCV

我們讓 Pi 在黑底上畫一個綠圈，存到家目錄。打開圖片，就能檢查畫布大小、顏色和線條。

第一次上課先照第 00 章安裝系統工具，在終端機執行 `bash ~/ba5077/scripts/setup_cv.sh`。看到最後一行直譯器路徑，再到 Thonny 右下角選它。

> **本課檔案與環境**
> - 使用環境：`~/venvs/aiot-cv`
> - 環境快速檢查：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - 本機位置：`~/ba5077/chapters/ch11-opencv-env/draw_circle.py`
> - [GitHub 檢視 draw_circle.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch11-opencv-env/draw_circle.py)
> - 單檔下載：`curl -fLO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch11-opencv-env/draw_circle.py`

在 Pi 上執行 `~/venvs/aiot-cv/bin/python ~/ba5077/chapters/ch11-opencv-env/draw_circle.py`，或用 Thonny 開啟同一份檔案。

從檔案管理員打開家目錄的 aiot-circle.png。黑色畫布寬 320、高 180，圓心在正中央。再次執行會更新同名圖片。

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

陣列先寫高、再寫寬，畫圓的位置卻用 (x, y)。圓心 (160, 90) 正好是寬與高各一半。色彩依藍、綠、紅排列，只有中間的數值是 255。

<!-- INSTRUCTOR_NOTE -->

看見 No module named cv2 時，先看 Thonny 右下角的路徑。選好 aiot-cv 後重啟後端，再做一次上方的快速檢查。

**換你試試**　把半徑從 45 改成 70。猜猜圓會先碰到上緣還是右緣，再打開新圖比對。
