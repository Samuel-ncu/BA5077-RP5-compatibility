# 05｜讓 Pi 連上網路：IP、SSH 與第一個網頁伺服器

這一章用一台筆電打開 Pi 的終端機和第一個網頁。先把兩台設備接到同一個老師允許互連的課堂網路。開著 Pi 的螢幕和鍵盤，方便連不上時回到 Pi 檢查。

## 先讀 Pi 的地址

在 Pi 桌面的「終端機」執行：

```bash
hostname -I
```

例如看到 `192.168.1.42`。以下指令與網址都用這個示範地址，請替換成自己 Pi 在課堂網路上的地址。若沒有任何輸出，先點 Pi 桌面右上角的網路圖示確認已連線。若有多個地址，請老師協助辨認筆電所在網路的那一個。

## 用筆電連上 Pi 的終端機

先在 Pi 確認 SSH 服務：

```bash
systemctl is-active ssh
```

看到 `active` 就可以從筆電登入。若顯示 `inactive`，回 Pi 桌面的「Raspberry Pi Configuration」，在「Interfaces」頁啟用 SSH，或請老師確認課堂的遠端登入方式。

在 Windows 筆電開啟「PowerShell」，把 `student` 換成你在 Pi 上建立的帳號，地址換成上一節讀到的值：

```powershell
ssh -l student 192.168.1.42
```

若第一次連線詢問是否接受主機指紋，先和老師核對這台 Pi 的指紋，再接受。用課堂設定的驗證方式登入。登入成功後會看到 Pi 的命令提示，例如 `student@ba5077-pi01:~$`。若 `Permission denied`，先確認使用的是 Pi 帳號，並核對第 04 章選的驗證方式。

## 在 Pi 裝好網頁服務

回到 Pi 桌面的「終端機」更新可安裝工具的清單：

```bash
sudo apt update
```

等它回到提示符號且沒有 `E:` 錯誤。若看到 `Temporary failure resolving`，先確認 Pi 能上網，再重跑這一格。

安裝 Apache：

```bash
sudo apt install -y apache2 curl
```

看到結束時回到提示符號且沒有安裝錯誤，就驗證服務。若出現 `Unable to locate package apache2`，回上一格確認更新成功。

在 Pi 的終端機測試自己的網頁：

```bash
curl -sS -o /dev/null -w 'HTTP %{http_code}\n' http://localhost/
```

看到 `HTTP 200` 表示 Pi 回傳了網頁。若看到 `Failed to connect`，先請老師確認 Apache 服務是否啟動。

## 在筆電開同一個網頁

開啟筆電瀏覽器，在網址列輸入 Pi 的地址。例如 http://192.168.1.42/ 。看到 Apache 預設首頁就完成。若 Pi 已顯示 `HTTP 200` 而筆電逾時，先核對兩台設備的網路和 Pi 的地址。只在課堂區網測試。

瀏覽器向 Pi 要一頁資料，這是 HTTP 請求。Apache 把網頁送回去，這是回應。SSH 連線讓你操作 Pi 的終端機，HTTP 則讓你在瀏覽器讀網頁。

<!-- INSTRUCTOR_NOTE -->

## 用 Python 看一次請求和回應

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

**前面成功即可跳過。** 需要拆開看 HTTP 的同學，在 Pi 桌面的 Thonny 選「檔案 → 開啟」，開啟 [hello_http.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch05-http/hello_http.py)。如果已依第 00 章下載教材，檔案在 `~/ba5077/chapters/ch05-http/hello_http.py`。按工具列綠色的執行鍵。範例會執行一個完整的本機測試，完成後自動關閉服務。

```python
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import urlopen


class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello, AIoT!")


with HTTPServer(("127.0.0.1", 0), DemoHandler) as server:
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5) as response:
            print("HTTP", response.status)
            print(response.read().decode())
    finally:
        server.shutdown()
        thread.join()
```

Shell 應出現 `HTTP 200` 和 `Hello, AIoT!`。若看到 `SyntaxError`，先比對引號和括號，再從程式區塊重新複製。程式只在 Pi 本機接收請求，沿用前面 Apache 的方法可驗證跨裝置瀏覽。

**換你試試。** 修改程式裡回應的英文文字，再執行一次。比對 Shell 中哪一行改變，哪一行沿用原來的狀態碼。
