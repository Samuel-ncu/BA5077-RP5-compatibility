# 14｜把相機看到的一刻存成 JPEG

我們在家目錄的 Pictures 資料夾留下一張 JPEG。每張照片有自己的時間檔名，再拍一次就能比較兩張。

先完成第 13 章的型號與影格檢查。將鏡頭對準課堂素材，等其他預覽結束，再執行下列程式。

> **本課檔案與環境**
> - 使用環境：`~/venvs/aiot-cv`
> - 環境快速檢查：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - 本機位置：`~/ba5077/chapters/ch14-picamera2-photo/capture.py`
> - [GitHub 檢視 capture.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch14-picamera2-photo/capture.py)
> - 單檔下載：`curl -fLO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch14-picamera2-photo/capture.py`

在 Pi 上執行 `~/venvs/aiot-cv/bin/python ~/ba5077/chapters/ch14-picamera2-photo/capture.py`，或用 Thonny 開啟同一份檔案。

從 Shell 複製輸出的完整路徑到檔案管理員，開圖確認主體在畫面內。檔案大小應大於零。

```python
from datetime import datetime
from pathlib import Path
from time import sleep

from picamera2 import Picamera2

folder = Path.home() / "Pictures"
folder.mkdir(exist_ok=True)
output = folder / datetime.now().strftime("aiot-%Y%m%d-%H%M%S-%f.jpg")
with Picamera2() as camera:
    camera.configure(camera.create_still_configuration(main={"size": (1920, 1080)}))
    camera.start()
    sleep(1)
    camera.capture_file(str(output))
print(output, output.stat().st_size, "bytes")
```

create_still_configuration 決定照片的尺寸。start() 後留一秒讓自動曝光調整，capture_file 則按副檔名把照片編成 JPEG。

<!-- INSTRUCTOR_NOTE -->

Device or resource busy 表示相機可能仍被上一支程式占用，先停止該程式。找不到照片時，依 Shell 列出的 Pictures 路徑開啟。

**換你試試**　把尺寸改成 (640, 480)，保持場景相同再拍一張，比較檔案大小與放大後的細節。
