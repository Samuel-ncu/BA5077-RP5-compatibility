# 14｜把相機看到的一刻存成 JPEG

把鏡頭對準桌上的課堂素材，存下一張 JPEG。檔名包含拍攝時間，可以連拍兩次再比較。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機位置：~/ba5077/chapters/ch14-picamera2-photo/capture.py
- 完整路徑範例：`~/ba5077/chapters/ch14-picamera2-photo/capture.py`
- [GitHub 檢視 capture.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch14-picamera2-photo/capture.py)

先完成第 13 章的列相機和取影格。開始前關閉相機預覽和其他取像程式，並避開同學的臉或姓名。

## 檢查工具是否就緒

**前面成功即可跳過。** 如果第 11 章的 aiot-cv 安裝成功，而且之前已確認本課所需套件可以匯入，直接到「在 Thonny 開啟範例」。若要確認工具，在 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "from picamera2 import Picamera2; print('OK')"
```

看到 OK 就可繼續。若顯示找不到 Python 執行檔，回第 11 章補做 aiot-cv 安裝。
若出現 No module named picamera2，先回第 00 章執行系統工具的安裝步驟，確認其中的 python3-picamera2 安裝完成，再跑第 11 章的建置區塊。不要用 Thonny 的套件管理畫面安裝相機套件。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若看不到環境名稱，點右下角並依第 00 章選擇執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。從「File（檔案）→ Open（開啟）」選本課檔案。若在選檔視窗找不到，回第 00 章確認教材資料夾，或使用下方的單檔下載。開啟後按工具列的綠色 Run（執行）鍵。

Shell 印出完整路徑與正的檔案大小，例如 `~/Pictures/aiot-20261202-101500-123456.jpg`。複製自己看到的路徑，在 Pi 的「檔案管理員」按 Ctrl+L，貼上後按 Enter。看到 JPEG 且主體在畫面內就完成。若出現找不到檔案，請貼上這一次輸出的檔名，保留副檔名 .jpg。影像只會存檔，Thonny 執行時沒有預覽是正常的。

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

create_still_configuration 設定圖片尺寸。相機開啟後等一秒讓曝光調整，capture_file 依副檔名把影像存成 JPEG。檔名包含微秒，短時間重拍也能保留不同檔案。

如果 Thonny 報 No module named picamera2，先回到右下角核對執行檔，按工具列的紅色停止鍵重新啟動 Shell，再用「檢查工具是否就緒」確認套件。

如果看到 Device or resource busy，關掉仍在運作的相機預覽，並用紅色停止鍵停掉先前的取像程式。若仍無法偵測相機，回第 13 章查清單。

<!-- INSTRUCTOR_NOTE -->

## 手邊只有單檔下載時

**前面成功即可跳過。** 若要在 Pi 的終端機單獨下載範例，可執行：

```bash
curl -fL -o "$HOME/capture.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch14-picamera2-photo/capture.py"
```

成功時，檔案管理員會在自己的資料夾顯示 capture.py。可開啟 `~/capture.py`。同名檔會被更新，請先保留自己改過的練習。若下載顯示 404，先核對完整網址，或按上方「GitHub 檢視」找同一個檔名。

**換你試試。** 在練習副本把 (1920, 1080) 改成 (640, 480)，同一場景重拍，打開兩張圖片比較細節。
