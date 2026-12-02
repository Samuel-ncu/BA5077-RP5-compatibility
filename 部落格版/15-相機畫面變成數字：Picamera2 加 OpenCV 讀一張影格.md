# 15｜從彩色影格讀出中央亮度

這次直接把相機影格交給 OpenCV。觀察彩色與灰階的尺寸，再用中央像素的亮度讀懂鏡頭前的變化。

沿用第 13 章接好的相機與第 11 章的環境。讓鏡頭中央對準一塊白紙，執行下列程式。

> **本課檔案與環境**
> - 使用環境：`~/venvs/aiot-cv`
> - 環境快速檢查：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - 本機位置：`~/ba5077/chapters/ch15-camera-gray/read_frame.py`
> - [GitHub 檢視 read_frame.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch15-camera-gray/read_frame.py)
> - 單檔下載：`curl -fLO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch15-camera-gray/read_frame.py`

在 Pi 上執行 `~/venvs/aiot-cv/bin/python ~/ba5077/chapters/ch15-camera-gray/read_frame.py`，或用 Thonny 開啟同一份檔案。

Shell 會列出 (240, 320, 3) 和 (240, 320)，最後一行是 0～255 之間的中央亮度。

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

Picamera2 的 RGB888 在這個陣列按 B、G、R 排列，因此選 COLOR_BGR2GRAY。轉換保留每一個位置，但每格只剩一個亮度值。

<!-- INSTRUCTOR_NOTE -->

如果出現 No module named picamera2，先執行本頁快速檢查。系統套件由第 00 章的 apt 指令安裝，環境由 setup_cv.sh 建立後才能讀到。

**換你試試**　讓鏡頭中央改對深色紙，再跑一次。記下兩次中央亮度，觀察自動曝光對差距的影響。
