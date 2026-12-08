# 13｜讓 Pi 回報第一張相機影格

先確認 Pi 認得相機，再讓 Python 取一張影格。你會看到相機名稱和影格大小。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機位置：~/ba5077/chapters/ch13-camera-check/check_camera.py
- 完整路徑範例：`~/ba5077/chapters/ch13-camera-check/check_camera.py`
- [GitHub 檢視 check_camera.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch13-camera-check/check_camera.py)

已接好的相機可以直接查清單。相機尚未接上時，請和老師核對排線方向。先把 Pi 關機並拔電，確認接的是 CAM/DISP 接頭、排線已平整放好且扣緊，再上電。

在 Pi 桌面的「終端機」列出相機：

```bash
rpicam-hello --list-cameras
```

看到 0: 後有型號，例如 imx708，就可以取影格。若顯示 No cameras available!，先關機拔電，和老師核對排線與接頭再開機。若顯示 command not found，回第 00 章確認 rpicam-apps 已安裝。

## 檢查工具是否就緒

**前面成功即可跳過。** 如果第 11 章的 aiot-cv 安裝成功，而且之前已確認本課所需套件可以匯入，直接到「在 Thonny 開啟範例」。若要確認工具，在 Pi 的「終端機」執行：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "from picamera2 import Picamera2; print('OK')"
```

看到 OK 就可繼續。若顯示找不到 Python 執行檔，回第 11 章補做 aiot-cv 安裝。
若出現 No module named picamera2，先回第 00 章執行系統工具的安裝步驟，確認其中的 python3-picamera2 安裝完成，再跑第 11 章的建置區塊。不要用 Thonny 的套件管理畫面安裝相機套件。

## 在 Thonny 開啟範例

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若看不到環境名稱，點右下角並依第 00 章選擇執行檔，再按工具列的紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。從「File（檔案）→ Open（開啟）」選本課檔案。若在選檔視窗找不到，回第 00 章確認教材資料夾，或使用下方的單檔下載。開啟後按工具列的綠色 Run（執行）鍵。

Shell 應顯示「取得影格 (480, 640, 3)」。這行依序是高、寬和每格的顏色數。程式只取一張影格，看到這行就完成。

```python
from picamera2 import Picamera2

with Picamera2() as camera:
    config = camera.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
    camera.configure(config)
    camera.start()
    frame = camera.capture_array()
    print("取得影格", frame.shape)
```

size 設定寬和高，capture_array() 傳回的圖則先列高。程式離開 with 時會把相機交回系統。

如果 Thonny 報 No module named picamera2，先回到右下角核對執行檔，按工具列的紅色停止鍵重新啟動 Shell，再用「檢查工具是否就緒」確認套件。

如果看到 Device or resource busy，關掉仍在運作的相機預覽，並用紅色停止鍵停掉先前的取像程式。若仍無法偵測相機，回第 13 章查清單。

<!-- INSTRUCTOR_NOTE -->

## 想先用視窗看相機畫面

**前面成功即可跳過。** 要看取像區域時，先關掉其他相機程式，再到 Pi 桌面「終端機」執行：

```bash
rpicam-hello -t 3000
```

預覽約三秒後關閉。若出現無法開啟預覽視窗，回有畫面的 Pi 桌面操作，再確認沒有其他程式占用相機。

## 手邊只有單檔下載時

**前面成功即可跳過。** 若要在 Pi 的終端機單獨下載範例，可執行：

```bash
curl -fL -o "$HOME/check_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch13-camera-check/check_camera.py"
```

成功時，檔案管理員會在自己的資料夾顯示 check_camera.py。可開啟 `~/check_camera.py`。同名檔會被更新，請先保留自己改過的練習。若下載顯示 404，先核對完整網址，或按上方「GitHub 檢視」找同一個檔名。

**換你試試。** 存一份練習副本，把相機設定的寬高改為 (320, 240)，再讀一次 Shell 裡的前兩個數字。
