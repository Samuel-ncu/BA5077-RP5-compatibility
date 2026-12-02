# 13｜讓 Pi 回報第一張相機影格

先讓系統報出相機型號，再讓 Python 取一張圖。兩個結果分別告訴你排線接通了，以及程式拿得到像素。

若相機尚未接上，關機、拔電，依板上 CAM/DISP 標示與連接器接點方向插好相容排線並扣緊，再上電。已接好的相機可直接在 Pi 桌面終端機執行 `rpicam-hello --list-cameras`，找到編號 0 和型號後，用 `rpicam-hello -t 3000` 看三秒預覽。等視窗關閉再跑範例。

> **本課檔案與環境**
> - 使用環境：`~/venvs/aiot-cv`
> - 環境快速檢查：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - 本機位置：`~/ba5077/chapters/ch13-camera-check/check_camera.py`
> - [GitHub 檢視 check_camera.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch13-camera-check/check_camera.py)
> - 單檔下載：`curl -fLO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch13-camera-check/check_camera.py`

在 Pi 上執行 `~/venvs/aiot-cv/bin/python ~/ba5077/chapters/ch13-camera-check/check_camera.py`，或用 Thonny 開啟同一份檔案。

Shell 應顯示「取得影格 (480, 640, 3)」。此程式只取一張，不需一直保持預覽。

```python
from picamera2 import Picamera2

with Picamera2() as camera:
    config = camera.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
    camera.configure(config)
    camera.start()
    frame = camera.capture_array()
    print("取得影格", frame.shape)
```

size 以寬、高指定相機輸出，capture_array() 收到的陣列則先列高。with 區塊在結束時把相機交還給下一支程式。

<!-- INSTRUCTOR_NOTE -->

若出現 No cameras available!，先看系統清單。清單也是空的才關機檢查排線。若顯示 Device or resource busy，關閉仍在取像的預覽程式。

**換你試試**　把尺寸改成 (320, 240)，比較輸出前兩個數字如何排列。
