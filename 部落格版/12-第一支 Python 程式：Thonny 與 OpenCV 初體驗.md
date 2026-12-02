# 12｜一個綠色像素有多亮？

我們做一張只有六個像素的圖片，讓其中一個變綠。把它轉成灰階後，可以直接從數字找回它的位置。

在 Thonny 用 File → Open 開啟下列檔案，按綠色 Run。先在 Shell 找到 Hello, Pi! 與直譯器路徑。

> **本課檔案與環境**
> - 使用環境：`~/venvs/aiot-cv`
> - 環境快速檢查：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - 本機位置：`~/ba5077/chapters/ch12-first-opencv/first_image.py`
> - [GitHub 檢視 first_image.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch12-first-opencv/first_image.py)
> - 單檔下載：`curl -fLO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch12-first-opencv/first_image.py`

在 Pi 上執行 `~/venvs/aiot-cv/bin/python ~/ba5077/chapters/ch12-first-opencv/first_image.py`，或用 Thonny 開啟同一份檔案。

彩色尺寸是 (2, 3, 3)，灰階是 (2, 3)。第一列中間應有一個非零值，其餘為零。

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

image[0, 1] 選第一列第二格。最後一維放藍、綠、紅三個值。cvtColor 將三個通道按亮度權重合成一個數，所以綠色轉灰階後也能亮起來。

<!-- INSTRUCTOR_NOTE -->

如果 Shell 說 No module named cv2，回第 00 章的直譯器步驟，對照 Hello 訊息預期使用的 aiot-cv 路徑。

**換你試試**　把綠色改成 (255, 0, 0)。先猜同一格變亮還是變暗，再比數字。
