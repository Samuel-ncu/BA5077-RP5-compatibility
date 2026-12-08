# 00～56 章遷移與驗收紀錄

## 2026-12-02 正式定稿與上線

**教材完成度 100%（57/57 章）。** Ch 00～56 的 115 學年繁中教材已在 GitHub main 定稿，DigitHouse 的 57 篇正式頁均確認回傳 HTTP 200。入口見 [115 學年 BA5077 Trixie 課程](https://digithouse.net/ba5077-aiot-product-development-115-trixie?locale=zh-TW)。

| 課程分組 | 章節 | 已定稿上線 | AGENTS.md 零基礎五項審查 |
|---|---|---:|---|
| 導航與環境基礎 | Ch 00 | 1/1 | 通過 |
| 系統與工具入門 | Ch 01～10 | 10/10 | 通過 |
| aiot-cv 影像處理與特徵 | Ch 11～38 | 28/28 | 通過 |
| aiot-yolo 物件偵測與 Flask | Ch 39～45 | 7/7 | 通過 |
| 本地語言模型服務（Ollama） | Ch 46 | 1/1 | 通過 |
| aiot-edge 輕量模型與 MediaPipe | Ch 47～53 | 7/7 | 通過 |
| aiot-cv 綜合應用與 OCR 收尾 | Ch 54～56 | 3/3 | 通過 |
| **全系列** | **Ch 00～56** | **57/57** | **57/57 通過** |

審查依 [AGENTS.md 第 5.3 節](./AGENTS.md#53-零基礎學生閱讀與操作審查規則每章完稿必檢) 核對指令單一化、主線防呆、畫面用詞、具體範例、驗證與排錯。各章依教師確認的 Gemini 複查結果定稿。最後六篇的分頁標題與摘要符合核准稿，23 個程式碼區塊與 GitHub 逐字一致。最後一批原稿提交為 6b24da73e414a2839404c94b17e3b56c8b3612ba。

本表記錄教材審查與公開上線。乾淨 Trixie 非 pi 帳號、實體相機、其他硬體與各章延伸情境的驗收範圍，依下方實測紀錄追蹤。第 00 章正式頁的環境對照依既有決定採清單呈現。

## 改寫前基線

基線：6f01f37。下表記錄改寫前學生頁與其連結的 repo 範例。行號為基線版本。舊課號欄含歷史對應標題，不一概判為程式錯誤。記錄中未寫明 Trixie 重跑的情境一律待核。所有章均未依新標準通過非 pi 帳號 Clean-Room。

|章|環境路徑或名稱（含日期）|硬編碼行／舊課號行|Python 區塊／範例檔問題|Bookworm 或待重跑情境（原文摘記）|
|---|---|---|---|---|
| 00-導讀：從 Bookworm 到 Trixie，這套教材改了什麼 | /home/pi/myenv, ba5077-camera-contrib-trixie-20261110, ba5077-contrib-trixie-20261109, ba5077-mediapipe-trixie-20261112, ba5077-picamera2-opencv-trixie-20261109, ba5077-yolo-camera-trixie-20261112, ba5077-yolov8-cpu-trixie-20261110, myenv | 00-導讀：從 Bookworm 到 Trixie，這套教材改了什麼.md:85 ／ 00-導讀：從 Bookworm 到 Trixie，這套教材改了什麼.md:3,28,38,59,65,68,79,106,107,123,127 | 0 段；0 個本機連結檔 | 上學期有同學拿著自己剛燒好的 Raspberry Pi 5 來問我：「老師，我照文章打 `pip install mediapipe`，為什麼後面的程式一直說 `mp` 沒有 `solutions`？」我回頭一查才發現，不是他打錯，而是**他的系統和寫文章那時候已經不是同一代了**。原課程大多寫於 2025 年 4 月，那時我們用的是 Raspberry Pi OS Bookw；Bookworm 和 Trixie 是什麼，為什麼版本不同會讓同一段程式跑出不同結果。；這次部落格版怎麼重新整理課程，以及「已實測」「尚未實測」的標示是什麼意思。；／ Bookworm ／ Debian 12 ／ 2023-10-10 ／ Raspberry Pi OS 發行說明：`2023-10-10: Based on Debian bookworm release` ／ |
| 01-這門課要帶你做出什麼？BA5077 AIoT 課程地圖 | 未列具名路徑 | — ／ 01-這門課要帶你做出什麼？BA5077 AIoT 課程地圖.md:3,5 | 0 段；0 個本機連結檔 | 未列舊版情境 |
| 02-認識你的小電腦：Raspberry Pi 5 與 Raspberry Pi OS | 未列具名路徑 | — ／ 02-認識你的小電腦：Raspberry Pi 5 與 Raspberry Pi OS.md:3,5 | 0 段；0 個本機連結檔 | 看懂舊系統（Bookworm）和目前系統（Trixie）的輸出差在哪裡。；舊課程機器（Bookworm）當時的輸出是 `Python 3.11.2`、`Debian GNU/Linux 12 (bookworm)`、microSD 約 29.7G、記憶體一樣是 7.9Gi。；／ 項目 ／ 舊課程機器（Bookworm） ／ 目前機器（Trixie） ／；Python 版本不同，可能讓同一個套件裝不起來或用法改變。所以**不能把 Bookworm 上成功的結果，直接當作 Trixie 也會成功**。 |
| 03-網路與作業系統入門：介面狀態、名稱解析與 Linux 目錄 | 未列具名路徑 | — ／ 03-網路與作業系統入門：介面狀態、名稱解析與 Linux 目錄.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：文中可以照做的查詢指令，都已在目前 Trixie 實測（2026-11-09）。依 56 篇完成度分類屬於「待核」：電腦與 RP5 直連的網段設定、外網排錯，目前只有觀念說明，**尚未實測**。；2. **電腦直接接 RP5**：兩端用網路線直連。沒有路由器時，**不能假設會自動拿到地址**，兩端要設定相容的位址。（本篇只說明觀念，直連設定**尚未實測**。）；舊課程機器（Bookworm）當時用網路線，`eth0` 的輸出是 `up`，`localhost` 的查詢結果與上面相同。 |
| 04-動手安裝 Raspberry Pi OS：用 Imager 燒錄與第一次開機 | 未列具名路徑 | — ／ 04-動手安裝 Raspberry Pi OS：用 Imager 燒錄與第一次開機.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態：燒錄與第一次開機尚未實測。** 依 56 篇完成度分類屬於「未完成」：目前只確認現有 RP5 可以開機、SSH 登入並執行 Python；用 Imager 寫入備用卡、第一次開機都需要現場操作，還沒做。下面的步驟依官方資料整理，**畫面文字以你當下的 Imager 為準**，本篇沒有安裝畫面截圖。；本篇尚未實測，沒有安裝畫面截圖。開機後的系統資訊畫面，可以參考新 02 的成果圖——但那是**既有系統**，不是一次全新安裝的結果。 |
| 05-讓 Pi 連上網路：IP、SSH 與第一個網頁伺服器 | 未列具名路徑 | — ／ 05-讓 Pi 連上網路：IP、SSH 與第一個網頁伺服器.md:3,5,78,129 | 1 段；2 個本機連結檔 | 本篇狀態**：已在目前 Trixie 實測。Python 本機網頁（2026-11-09）、Windows 跨裝置請求（2026-11-10）、Apache 安裝與從 Windows 瀏覽器開啟（2026-11-11）都有紀錄。**修改 Apache 首頁的練習尚未實測**；SSH 登入與 Apache 的設定步驟沒有補拍截圖；乾淨重灌的系統也還沒驗證。；操作截圖（舊環境 Bookworm，2026-10-29）：同一個本機 HTTP 範例在舊機器的執行結果，保留作為比較。；用 `/etc/dhcpcd.conf` 設定固定 IP**：Raspberry Pi 官方在 Bookworm 發布文章中說明，Bookworm 起預設改用 NetworkManager 管理網路，取代 dhcpcd。所以這個做法不適用於目前的系統；固定 IP 的新做法本教材**尚未實測**。；`ping`、`ufw allow 80`（防火牆規則）、`/etc/rc.local` 開機自動執行、`apt upgrade` 全面升級：本教材都**尚未實測**，也不是完成這一課的必要步驟。 |
| 06-遠端看見 Pi 的桌面：wayvnc 與 VNC Viewer | 未列具名路徑 | — ／ 06-遠端看見 Pi 的桌面：wayvnc 與 VNC Viewer.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：依 56 篇完成度分類屬於「未完成」。2026-11-12 只驗證了**伺服器與網路這一端**：wayvnc 的服務狀態、5900 埠和連線回應。**用帳號密碼登入 VNC、看到桌面的畫面尚未實測**（密碼只能由帳號持有人輸入），也還沒有截圖。在 RP5 打開 VNC 的兩種方法同樣**尚未實測**。另一條路線 Raspberry Pi Connect 桌面分享（；為什麼舊教學的指令不能用？** Raspberry Pi 官方在 Bookworm 發布文章和發行說明（2023-10-10）中說明：桌面改用 Wayland 之後，VNC 伺服器由 RealVNC 換成 **wayvnc**。舊課程那台機器跑的是 X11，用的是 RealVNC 的 `vncserver-x11-serviced`；目前這台 Trixie 用的是 wayvnc；【圖片預留：VNC 登入後的 RP5 桌面】** 尚未實測，repo 裡沒有這張圖，待帳號持有人登入後補拍。 |
| 07-把 Pi 的視窗借到 Windows：MobaXterm 與 X11 轉發 | 未列具名路徑 | — ／ 07-把 Pi 的視窗借到 Windows：MobaXterm 與 X11 轉發.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態：MobaXterm 的 X11 視窗轉發尚未實測。** 依 56 篇完成度分類屬於「未完成」：測試用的 Windows 沒有安裝 MobaXterm，也沒有 X server，所以還沒有看到 RP5 的視窗出現在 Windows 上。已實測的部分是：RP5 端允許 X11 轉發（2026-11-12）、Raspberry Pi Connect 的狀態（2026-11-；MobaXterm 的設定步驟（尚未實測）。；【圖片預留：MobaXterm 中 RP5 程式視窗出現在 Windows 桌面】** 尚未實測，repo 裡沒有這張圖，待 Windows 安裝 MobaXterm 後補拍。；／ `X11Forwarding no` ／ RP5 的 SSH 設定關掉了轉發 ／ 需要用 `sudo nano /etc/ssh/sshd_config` 改成 `yes`，再 `sudo systemctl restart ssh`（本教材的機器本來就是 `yes`，**這個修改尚未實測**） ／ |
| 08-終端機入門：最常用的 UNIX 指令 | 未列具名路徑 | — ／ 08-終端機入門：最常用的 UNIX 指令.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：依 56 篇完成度分類屬於「待核」。建立、移動、權限、封存、搜尋、磁碟與回送測試，已在目前 Trixie 實測（2026-11-10，透過 Raspberry Pi Connect 遠端終端機）。原文的 `rm`、`chown`、`top`、`htop`、`kill`、`pkill` 等管理指令**尚未實測**。；舊課程機器（Bookworm）的輸出是 `aarch64`、`Python 3.11.2`、`/usr/bin/apt`；目前 Trixie 的 Python 是 `Python 3.13.5`（見新 02）。；原文還介紹了 `ls -a`（顯示隱藏檔）、`cd ..`（回上一層）、`rm`／`rm -r`（刪除檔案或資料夾）、`chown`（改擁有者）、`top`／`htop`（看執行中的程式）、`kill`／`pkill`（結束程式）、`man`（查說明書）。這些本教材**尚未實測**。特別提醒：`rm -r` 刪掉就沒有資源回收筒，不要對不確定的路徑使用。 |
| 09-在終端機裡改檔案：nano 與 vi | 未列具名路徑 | — ／ 09-在終端機裡改檔案：nano 與 vi.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：依 56 篇完成度分類屬於「待核」。nano 和 vi 的「輸入一行、存檔、離開、讀回」已實測（2026-10-29，**舊環境 Bookworm** 的 RP5 桌面終端機）。搜尋、復原等進階操作**尚未實測**。；舊環境（Bookworm）的實際讀回輸出：；操作截圖：nano 輸入練習文字的畫面（2026-10-29，舊環境 Bookworm），已裁切。；操作截圖：vi 插入模式輸入文字的畫面（舊環境 Bookworm），已裁切。 |
| 10-用 qiv 在終端機開圖片（順便學 apt 安裝） | 未列具名路徑 | — ／ 10-用 qiv 在終端機開圖片（順便學 apt 安裝）.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：已在目前 Trixie 實測（2026-11-11）：從零安裝 qiv 3.0.1、用三種方法確認，並在 RP5 桌面開啟圖片截圖。開圖截圖是老師從 SSH 指定桌面顯示啟動的，**學生在桌面終端機手動輸入、以及按鍵操作，尚未實測**。；原文另外介紹了全螢幕 `qiv -f`、幻燈片 `qiv -m -d 3`（每 3 秒換一張）、開啟系統桌布資料夾的圖片，以及安裝 `libjpeg-dev`、`libpng-dev`。這些本教材**尚未實測**；只是看圖的話，步驟 2 安裝的 qiv 就夠了。 |
| 11-在 Thonny 準備 OpenCV 工具箱：虛擬環境與安裝 | 未列具名路徑 | — ／ 11-在 Thonny 準備 OpenCV 工具箱：虛擬環境與安裝.md:3,5,57,85、第14課-Trixie-OpenCV測試.py:1、第14課-Trixie-Thonny安裝.py:1 | 2 段；3 個本機連結檔 | 原文介紹了三種方法：`sudo apt install python3-opencv`、直接 `pip install opencv-python opencv-python-headless`，以及從原始碼編譯（需要安裝 `libatlas-base-dev`、`libgtk2.0-dev` 等，或使用第三方腳本）。這三種在目前 Trixie 上，本教材都**尚未實測**。本 |
| 12-第一支 Python 程式：Thonny 與 OpenCV 初體驗 | 未列具名路徑 | — ／ 12-第一支 Python 程式：Thonny 與 OpenCV 初體驗.md:3,5 | 3 段；1 個本機連結檔 | 未列舊版情境 |
| 13-接上相機模組並確認它活著：rpicam-hello | 未列具名路徑 | — ／ 13-接上相機模組並確認它活著：rpicam-hello.md:3,5 | 0 段；0 個本機連結檔；取得影格段缺完整程式 | 本篇狀態**：依 56 篇完成度分類屬於「未完成」。已經有「列出相機」和「用 Picamera2 取得一張影格」的紀錄（2026-10-29，紀錄沒有註明系統版本）。**實際接排線的過程沒有照片，也尚未實測**，因為已經接好、正常運作的相機沒有為這一課重新拆線。；原文使用 `libcamera-hello`、`libcamera-jpeg -o test.jpg`、`libcamera-vid -t 10000 -o test.h264`，並用 `sudo apt install -y libcamera-apps` 安裝。repo 教材記載，官方相機程式從 Bookworm 起改名為 `rpicam-*`，所以本教材一律用 `rpic；原文也示範了兩台相機用 `--camera 0`、`--camera 1` 指定，這部分本教材**尚未實測**。；【圖片預留：相機排線接到 RP5 的照片】** 尚未實測，repo 裡沒有這張圖，待現場接線時補拍。 |
| 14-用 Picamera2 拍一張照片並存檔 | /home/pi/myenv | 14-用 Picamera2 拍一張照片並存檔.md:7,96 ／ 14-用 Picamera2 拍一張照片並存檔.md:3,5,94 | 2 段；1 個本機連結檔 | 本篇狀態**：用 Thonny 執行 Picamera2 拍照、存成 JPEG 已實測，但用的是**舊環境 Bookworm** 的 `/home/pi/myenv`。這個環境在目前 Trixie 已經不存在，**在目前 Trixie 重新拍照尚未實測**。2026-11-11 在目前 Trixie 的 Thonny 只另外確認了「按 Run 時，程式的工作目錄會切到程式所在的；用 File → Open 開啟，確認右下角是相機環境，按綠色 **Run**。這個程式不會開預覽視窗。舊環境（Bookworm）的實際輸出：；操作截圖（舊環境 Bookworm）：Thonny 執行拍照程式，Shell 最後一行是 `photo saved: True`；右下角是舊環境 `/home/pi/myenv/bin/python3`。 |
| 15-相機畫面變成數字：Picamera2 加 OpenCV 讀一張影格 | /home/pi/ba5077-camera-contrib-trixie-20261110 | Thonny建立Trixie相機OpenCV擴充環境.py:4 ／ 15-相機畫面變成數字：Picamera2 加 OpenCV 讀一張影格.md:3,5 | 1 段；2 個本機連結檔 | 本篇狀態**：相機取一張影格並轉成灰階，已在 Thonny 實測，但輸出和截圖來自**舊環境 Bookworm**（Python 3.11）。目前 Trixie 已經建好「同時能用 Picamera2 和 OpenCV」的環境（2026-11-10），也確認能匯入兩者，但**本篇的程式在目前 Trixie 重新執行，尚未實測**。；舊環境（Bookworm）的實際輸出：；操作截圖（舊環境 Bookworm）：Thonny 執行本課程式，Shell 最後兩行是 `frame (240, 320, 3)`、`gray (240, 320)`；右下角是當時的相機環境。；Picamera2 拿畫面、OpenCV 處理畫面，兩個要放在**同一個環境**才能接力。`capture_array()` 讓相機直接給你一個陣列；彩色是「高 × 寬 × 3」，灰階是「高 × 寬」。本篇的輸出來自舊環境 Bookworm，目前 Trixie 的相機環境已建好，但本篇程式還沒在上面重跑。 |
| 16-兩種取像路線：rpicam-vid 錄影與 Picamera2 擷取 | /home/pi/opencv-course-env | 16-兩種取像路線：rpicam-vid 錄影與 Picamera2 擷取.md:137、第13課-讀回影片.py:4 ／ 16-兩種取像路線：rpicam-vid 錄影與 Picamera2 擷取.md:3,5,115,136,170,214、第13課-讀回影片.py:1,4 | 2 段；2 個本機連結檔 | 本篇狀態**：終端機錄影（`rpicam-vid`）、用 `ffprobe` 檢查影片、在 Thonny 讀回影片，已在**目前 Trixie**實測（2026-11-11）；錄影那一步是從另一台電腦以 SSH 執行的。Picamera2 限時預覽也在目前 Trixie 的 Thonny 實測過（2026-11-10），但預覽畫面拍到含帳號資訊的螢幕，所以沒有公開。**尚未實測；3. 在 RP5 桌面的終端機拿掉 `-n` 錄一次，看看預覽視窗；確認畫面中沒有不能公開的內容。這一項本次尚未實測，請以你自己看到的結果為準。 |
| 17-邊看邊錄：即時預覽、錄影與讀回 | /home/pi/ba5077-camera-contrib-trixie-20261110 | 17-邊看邊錄：即時預覽、錄影與讀回.md:20,38、第16課-即時錄影與預覽.py:5 ／ 17-邊看邊錄：即時預覽、錄影與讀回.md:3,5,144,196、第16課-即時錄影與預覽.py:1 | 1 段；1 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 按 Run 實測（2026-11-11）：跑滿 20 秒寫入 202 張、實測每秒 10.1 張、讀回 202 張；按 `q` 提早停止寫入 63 張、讀回 63 張。相機拍的是另一個螢幕上播放的**生成動畫**，不是實物。**尚未實測**：用影片播放器播放錄好的檔案（沒有截圖）、長時間錄影、錄聲音。這不是全新安裝的 |
| 18-讀一張圖並轉成灰階 | 未列具名路徑 | — ／ 18-讀一張圖並轉成灰階.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：讀圖、存檔、顯示視窗、按鍵關閉，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，OpenCV 4.12.0），附操作截圖。2026-11-11 把程式改成「到程式所在的資料夾找圖片」後，又在 Thonny 重跑一次並按鍵關閉，但**那次沒有另存新截圖**。用自己的照片是延伸練習，尚未實測。這不是全新安裝的系統。；練習**：把自己的照片另存到新的練習資料夾，修改程式裡的輸入和輸出檔名再跑一次。執行前先猜猜哪個部分在灰階下最難辨認，完成後用結果解釋。這是延伸練習，本次尚未實測，請記錄你自己的實際輸出。 |
| 19-在畫布上畫線、圓、橢圓與多邊形 | /home/pi/opencv-course-env | 19-在畫布上畫線、圓、橢圓與多邊形.md:20 ／ 19-在畫布上畫線、圓、橢圓與多邊形.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：畫圖、存檔、顯示視窗、按鍵關閉，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0），附兩張操作截圖。下方的成果圖之一來自較早用 OpenCV 4.10.0 執行同一段繪圖程式的輸出。改頂點、改成不封閉的練習尚未實測。這不是全新安裝的系統。；這些是延伸練習，本次尚未實測，請以你實際看到的結果為準。 |
| 20-把字寫上去：OpenCV 的八種字型 | /home/pi/opencv-course-env | 20-把字寫上去：OpenCV 的八種字型.md:21 ／ 20-把字寫上去：OpenCV 的八種字型.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：八種英文 Hershey 字型的繪製、存檔、顯示視窗、按鍵關閉，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0），附兩張操作截圖。**繁體中文字的繪製尚未實測**。改線寬、改大小的練習尚未實測。這不是全新安裝的系統。；這些是延伸練習，本次尚未實測，請以你實際看到的結果為準。 |
| 21-綜合練習：圖形加文字 | /home/pi/opencv-course-env | 21-綜合練習：圖形加文字.md:20 ／ 21-綜合練習：圖形加文字.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：在同一張圖上畫矩形、圓形和文字，存檔、顯示視窗、按鍵關閉，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0），附兩張操作截圖。調換繪製順序、改文字位置的練習尚未實測。這不是全新安裝的系統。；這些是延伸練習，本次尚未實測，請以你實際看到的結果為準。 |
| 22-只處理畫面的一塊：ROI | /home/pi/ba5077-picamera2-opencv-trixie-20261109, /home/pi/myenv | 22-只處理畫面的一塊：ROI.md:7,22,53 ／ 22-只處理畫面的一塊：ROI.md:3,5,39,167 | 3 段；3 個本機連結檔 | 本篇狀態**：即時相機的固定 ROI 已在**目前 Trixie** 的 Thonny 實測（2026-11-10）：相機對著實體白紙，顯示 936 張後按 `q` 結束，附兩張操作截圖。合成圖的 ROI 是在**舊環境**（`/home/pi/myenv`）的 Thonny 執行；照片 ROI 是較早用終端機 `python3` 執行的。**尚未實測**：原文「把 ROI 轉；原文先把影像縮成 400 × 300、水平翻轉，再把 ROI 轉成 HSV 色彩空間，**貼回原圖**同一個位置，最後用紅框標出範圍，按 Esc 結束。本篇只做到「固定位置裁切與顯示」，**原文的 HSV 轉換和貼回本次尚未實測**。HSV 是另一種表示顏色的方式，後面的顏色追蹤會再詳細介紹。；這些是延伸練習，本次尚未實測，請以你實際看到的結果為準。 |
| 23-找出物體的外框：輪廓偵測 | /home/pi/ba5077-camera-contrib-trixie-20261110 | 23-找出物體的外框：輪廓偵測.md:21 ／ 23-找出物體的外框：輪廓偵測.md:3,5,125,143 | 2 段；2 個本機連結檔 | 本篇狀態**：用可下載的校正素材找輪廓，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0），附操作截圖與結果圖。「自己拍照再透視校正」那一段是**舊環境**（Python 3.11、OpenCV 4.11）的紀錄，原始照片因為拍到現場環境沒有公開。**尚未實測**：用 Thonny 從拍照一路做；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 24-把輪廓簡化成多邊形 | 未列具名路徑 | — ／ 24-把輪廓簡化成多邊形.md:3,5,70,118,126,134、第34課-相機多邊形.py:6 | 2 段；1 個本機連結檔 | 本篇狀態**：用校正素材做多邊形近似，已在 Thonny 實測，但用的是**舊環境**（Python 3.11、NumPy 1.26.4、opencv-contrib-python 4.11.0.86）；**目前 Trixie 尚未重跑**。合成矩形的入門範例是較早用終端機執行的。**尚未實測**：原文的 `poly.png` 範例、改變誤差參數的練習、全新安裝的系統。；練習**：把 `0.02` 分別改成 `0.01` 和 `0.05`。執行前先預測三個圖形的頂點數，執行後記錄實際結果並解釋差異。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 25-凸包與凹缺點 | 未列具名路徑 | — ／ 25-凸包與凹缺點.md:3,5,120,128 | 2 段；1 個本機連結檔 | 本篇狀態**：用校正素材找凸包與凹缺點，已在 Thonny 實測，但用的是**舊環境**（Python 3.11、NumPy 1.26.4、opencv-contrib-python 4.11.0.86）；**目前 Trixie 尚未重跑**。合成凹多邊形的入門範例，以及「自己拍照再校正」的模式，都是較早用終端機執行的。**尚未實測**：原文的 `star.png` 範例、改變；練習**：把深度門檻 `10` 改成 `3` 和 `30`，先預測紅點數量，再執行比較。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 26-找圓形：霍夫圓偵測 | 未列具名路徑 | — ／ 26-找圓形：霍夫圓偵測.md:3,5,43,46,109,113、第30課-相機圓形.py:4,7 | 1 段；1 個本機連結檔 | 本篇狀態**：用校正素材找圓，已在 Thonny 實測，但用的是**舊環境**（Python 3.11、NumPy 1.26.4、opencv-contrib-python 4.11.0.86）；**目前 Trixie 尚未重跑**。**尚未實測**：原文的 `cup.jpg` 範例、改半徑範圍的練習、其他照片與即時相機、全新安裝的系統。；練習**：把 `maxRadius` 改成 `100`，先預測會不會漏抓，再執行驗證；接著把 `param2` 改成 `15`，看看有沒有多抓到不是圓的東西。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 27-跟著顏色走：HSV 紅色偵測與框選 | /home/pi/ba5077-camera-contrib-trixie-20261110 | 27-跟著顏色走：HSV 紅色偵測與框選.md:21、第28課-相機紅色追蹤.py:5 ／ 27-跟著顏色走：HSV 紅色偵測與框選.md:3,5,143、第28課-相機紅色追蹤.py:1 | 1 段；1 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 按 Run 實測（2026-11-11，Python 3.13.5、OpenCV 4.12.0）：相機拍螢幕上移動的紅色圓形，20.0 秒 1606 張影格、1606 次偵測，中心 x 從 40 移到 558。相機拍的是**生成動畫**，不是實物。**尚未實測**：按 `q` 停止（寫法與新 17 相同，新 17 已；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 28-前後兩張哪裡不一樣：影格差分找移動物體 | 未列具名路徑 | 28-前後兩張哪裡不一樣：影格差分找移動物體.md:7 ／ 28-前後兩張哪裡不一樣：影格差分找移動物體.md:3,5,78,122,126,130、第26課-影片影格差分.py:14 | 2 段；1 個本機連結檔 | 本篇狀態**：用相機短影片做首末影格差分，已在 Thonny 實測，但用的是 2026-10-29 建立的**舊環境**（`/home/pi/ba5077-contrib-20261029`）；**目前 Trixie 尚未重跑**。合成方塊的入門範例是較早用終端機執行的。**尚未實測**：原文的 `vtest.avi` 逐張框選、即時相機、長時間或真實場景的準確率、全新安裝的系；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 29-讓背景自己學：MOG 背景減法 | 未列具名路徑 | 29-讓背景自己學：MOG 背景減法.md:7 ／ 29-讓背景自己學：MOG 背景減法.md:3,5,71,119,123、第27課-影片MOG.py:20 | 2 段；1 個本機連結檔 | 本篇狀態**：用相機短影片跑 MOG，已在 Thonny 實測，但用的是 2026-10-29 建立的**舊環境**（`/home/pi/ba5077-contrib-20261029`）；**目前 Trixie 尚未重跑**。GMG 的單張黑圖範例是較早用終端機執行的。**尚未實測**：原文的即時相機版本、長時間學習效果、改 `history` 參數的練習、全新安裝的系統。；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 30-框住一個目標一路跟：CSRT 追蹤器 | /home/pi/ba5077-camera-contrib-trixie-20261110 | 30-框住一個目標一路跟：CSRT 追蹤器.md:20 ／ 30-框住一個目標一路跟：CSRT 追蹤器.md:3,5,136 | 1 段；2 個本機連結檔 | 本篇狀態**：用可下載的相機短影片做 CSRT 追蹤，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0）：12 張影格、11 次更新全部回報成功。即時相機拍 8 張的版本是較早用終端機執行的。**尚未實測**：原文的滑鼠框選目標（`selectROI`）、遮擋與目標離開畫面、多個相似物體、長時間；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 31-影像的指紋：SIFT、SURF、ORB 比一比 | /home/pi/ba5077-camera-contrib-trixie-20261110 | 31-影像的指紋：SIFT、SURF、ORB 比一比.md:20 ／ 31-影像的指紋：SIFT、SURF、ORB 比一比.md:3,5,139,157 | 1 段；2 個本機連結檔 | 本篇狀態**：兩張校正圖的 SIFT、ORB 特徵點，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、opencv-contrib-python 4.12.0.88）。**目前 Trixie 的 OpenCV 不能用 SURF**（2026-11-12 實際執行確認）。SURF 的數字來自較早另一套有啟用 nonfree；練習**：把 `ORB_create(nfeatures=1200)` 改成 `nfeatures=500`，預測 ORB 的點數會變成多少，再執行驗證。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 32-兩張圖怎麼對起來：特徵匹配 | 未列具名路徑 | — ／ 32-兩張圖怎麼對起來：特徵匹配.md:3,5,79,104 | 1 段；2 個本機連結檔 | 本篇狀態**：兩張校正圖的 SIFT 匹配，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、opencv-contrib-python 4.12.0.88）：567 組候選配對。SURF 匹配的結果來自較早有 nonfree 的環境（終端機紀錄），目前 Trixie 不能用 SURF。合成圖自我配對的範例是較早用終端機執；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 33-免授權的選擇：ORB 偵測與匹配 | 未列具名路徑 | — ／ 33-免授權的選擇：ORB 偵測與匹配.md:3,5,74,99 | 1 段；2 個本機連結檔 | 本篇狀態**：兩張校正圖的 ORB 偵測與匹配，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、opencv-contrib-python 4.12.0.88）：兩張各 1200 點、432 組候選配對。合成圖自我配對的範例是較早用終端機執行的。**尚未實測**：原文的 `box.png`／`box_in_scene.p；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 34-把相鄰照片接成全景 | /home/pi/opencv-course-env | 34-把相鄰照片接成全景.md:20,21,150 ／ 34-把相鄰照片接成全景.md:3,5,109,148、第36課-相鄰照片全景.py:1,5 | 1 段；1 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 按 Run 實測（2026-11-11，Python 3.13.5、OpenCV 4.12.0）：三張相鄰的港口照片拼接成功（`status 0`，1269 × 531），重疊太少的兩張回報 `status 1`。照片來自 OpenCV 官方測試資料，**不是 RP5 相機拍的**。**尚未實測**：用 RP5 相機；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 35-找出臉在哪裡：Haar 臉部偵測 | /home/pi/opencv-course-env | 35-找出臉在哪裡：Haar 臉部偵測.md:20 ／ 35-找出臉在哪裡：Haar 臉部偵測.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：用相機拍下的 **AI 生成虛構人物**素材做 Haar 臉部偵測，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0）：黑圖 0 張臉、素材 1 張臉。2026-11-11 把讀圖位置改成程式所在資料夾後又重跑一次，**那次沒有另存截圖**。**尚未實測**：真人、即時相機、不同角；練習**：把 `minNeighbors` 改成 `2` 和 `10`，先預測框的數量會怎麼變，再執行比較。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 36-認出是誰的臉：LBPH 臉部辨識 | /home/pi/ba5077-contrib-trixie-20261109 | 36-認出是誰的臉：LBPH 臉部辨識.md:20 ／ 36-認出是誰的臉：LBPH 臉部辨識.md:3,5 | 1 段；1 個本機連結檔 | 本篇狀態**：用 AI 生成虛構人物素材跑「偵測 → 訓練 → 預測」流程，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、OpenCV 4.12.0）。**這次訓練和預測用的是同一張臉，只驗證程式能跑，不是辨識效果。** 2026-11-11 修正讀圖位置後重跑，沒有另存截圖。**尚未實測**：真人資料、沒看過的照片、 |
| 37-改用神經網路找臉：OpenCV DNN | 未列具名路徑 | — ／ 37-改用神經網路找臉：OpenCV DNN.md:3,5,49,125,129,133 | 1 段；2 個本機連結檔 | 本篇狀態**：在 Thonny 下載 OpenCV 人臉模型、對 AI 生成虛構人物素材做單張偵測，已實測，但用的是**舊環境**（Python 3.11、NumPy 1.26.4、opencv-contrib-python 4.11.0.86）。2026-11-16 在**目前 Trixie**（Python 3.13.5、OpenCV 4.12.0）用終端機重跑下載與偵測，；練習**：把信心門檻從 `0.5` 改成 `0.9` 和 `0.2`，先預測框的數量會怎麼變，再執行比較。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 38-第一個物件偵測器：YOLOv4-tiny | /home/pi/ba5077-camera-contrib-trixie-20261110 | 38-第一個物件偵測器：YOLOv4-tiny.md:23 ／ 38-第一個物件偵測器：YOLOv4-tiny.md:3,5,55 | 1 段；3 個本機連結檔 | 尚未實測**：實體物品、移動中的物體、速度與準確率評估、全新安裝的系統。；練習**：把類別分數門檻從 `0.4` 改成 `0.8`，先預測還會剩幾個框，再執行驗證。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 39-YOLOv8 與 COCO：建立環境、訓練一回合 | /home/pi/ba5077-yolov8-cpu-trixie-20261110 | 39-YOLOv8 與 COCO：建立環境、訓練一回合.md:44、Thonny建立TrixieYOLOCPU環境.py:4 ／ 39-YOLOv8 與 COCO：建立環境、訓練一回合.md:3,5 | 4 段；3 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5）：另建 CPU 專用環境、用 COCO8 小資料集訓練 **1 回合**、重新載入權重推論一張圖。下載 `yolov8n.pt` 並列出類別名稱是在**舊環境**（Python 3.11、Ultralytics 8.3.50）實測。**尚未實測**：完整 COC；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 40-用 YOLOv8 偵測一張圖 | /home/pi/ba5077-yolov8-cpu-trixie-20261110 | 40-用 YOLOv8 偵測一張圖.md:20 ／ 40-用 YOLOv8 偵測一張圖.md:3,5 | 1 段；2 個本機連結檔 | 本篇狀態**：用**預訓練**的 `yolov8n.pt` 偵測一張相機拍下的 AI 生成物件圖，已在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、Ultralytics 8.4.208、PyTorch 2.15.0+cpu、OpenCV 5.0.0）：找到 cup、banana、apple。較早在**舊環境**也跑過同一；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 41-用 YOLOv8 偵測一段影片 | 未列具名路徑 | — ／ 41-用 YOLOv8 偵測一段影片.md:3,5 | 2 段；2 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、Ultralytics 8.4.208、OpenCV 5.0.0）：用程式把一張物件圖一點一點平移，做成 24 張的影片，逐格偵測、存成新影片、讀回、播放。**影片裡的移動是程式合成的，不是真實拍攝的動態影片。** 較早在**舊環境**（Python 3.11、；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 42-YOLOv8 接上相機：即時偵測 | /home/pi/ba5077-yolo-camera-trixie-20261112, ba5077-yolo-camera-trixie-20261112, myenv | 42-YOLOv8 接上相機：即時偵測.md:74 ／ 42-YOLOv8 接上相機：即時偵測.md:3,5 | 3 段；4 個本機連結檔 | 本篇狀態**：在**目前 Trixie**（2026-11-12）用 Thonny 建立「相機＋YOLO」環境，已實測；四張影格測試和 20 秒即時預覽，是用同一個環境**從 SSH 在 RP5 桌面上啟動**，不是在 Thonny 按 Run。2026-11-16 在 Thonny 按 Run 重跑四張影格測試，每張 4 個框、2.1 FPS，附操作截圖；框數比 11-12 ；練習**：把 `imgsz=320` 改成 `640`，先預測每秒張數會變多還是變少、框會不會更多，再執行比較。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 43-Picamera2 加 YOLOv8 的完整即時流程 | myenv | — ／ 43-Picamera2 加 YOLOv8 的完整即時流程.md:3,5 | 0 段；3 個本機連結檔 | 本篇狀態**：程式和新 42 相同。**目前 Trixie**（2026-11-12）的四張影格 2.1 FPS、20 秒預覽 8.08 FPS，是用同一個環境從 SSH 在 RP5 桌面上啟動的結果；四張影格的程式已在 2026-11-16 用 Thonny 按 Run 重跑（截圖見新 42），20 秒預覽的 Thonny 截圖仍待補。按 `q` 停止、重新開啟相機、兩分鐘連；練習**：設計一個 10 分鐘的測試計畫，列出你要記錄的項目（例如每分鐘的張數、溫度、記憶體），以及怎麼判斷「速度有沒有變慢」。這是思考練習，本次尚未實測。 |
| 44-圖片、影片、即時三種做法總比較 | 未列具名路徑 | — ／ 44-圖片、影片、即時三種做法總比較.md:3,5 | 0 段；0 個本機連結檔 | 本篇狀態**：這是**回顧篇**，沒有新的實驗，只整理新 40～新 43 已經記錄的結果；每個數字都標明出自哪一篇、哪個環境。**尚未實測**：用同一組有標註的影格公平比較準確率、數小時的長時間運作。；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 45-把偵測畫面搬上網頁：Flask 加 YOLO | myenv | — ／ 45-把偵測畫面搬上網頁：Flask 加 YOLO.md:3 | 2 段；3 個本機連結檔 | 舊環境**（Bookworm 的 `myenv`，2026-10-29）：Thonny 執行，RP5 相機經 YOLO 送到 **RP5 自己的瀏覽器**，150 張影格與兩分鐘串流。；尚未實測**：目前 Trixie 的相機網頁串流、別台電腦觀看相機直播、多人同時觀看、長時間運作、全新安裝的系統。；目前 Trixie 要做相機版，需要新 42 的相機 YOLO 環境再裝 Flask；**這個組合尚未實測**。 |
| 46-在 Pi 上跑語言模型：安裝 Ollama | 未列具名路徑 | — ／ 46-在 Pi 上跑語言模型：安裝 Ollama.md:3 | 1 段；2 個本機連結檔 | 較早的系統**（Bookworm，Ollama 0.9.0）：用 Thonny 透過 Python 呼叫 Ollama API，下載模型並推論。；尚未實測**：在 0.40.16 上重跑 Thonny 的 API 範例、較大的模型、全新安裝的系統。；練習**：把 `num_predict` 改成 `10`，先預測回答會變怎樣，再執行比較；再換一個你知道答案的問題，檢查模型答得對不對。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 47-輕量模型入門：TensorFlow Lite／LiteRT | 未列具名路徑 | — ／ 47-輕量模型入門：TensorFlow Lite／LiteRT.md:3 | 2 段；3 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5）：建立 LiteRT 環境、下載 MobileNetV1 量化模型、對一張相機拍下的 AI 生成物件圖做分類，前三名是 Granny Smith、banana、custard apple。下載模型的那一次用的是先前已建好的 LiteRT 環境，分類在新建的環境執；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 48-相機即時影像分類：MobileNetV1 | 未列具名路徑 | — ／ 48-相機即時影像分類：MobileNetV1.md:3 | 2 段；4 個本機連結檔 | 本篇狀態**：在**目前 Trixie** 的 Thonny 實測（2026-11-10，Python 3.13.5、LiteRT 2.3.0）：建立能用相機的 LiteRT 環境；關閉預覽跑 50 張；開啟預覽按 `q` 在第 131 張停止；重新開啟相機再跑 50 張。相機拍的是顯示 Thonny 的螢幕，分類標籤是 monitor、web site 之類。全黑、全白的負例；練習**：設計一個小實驗：準備 3 種在 1000 類裡的物品和 1 個空白背景，各拍 10 張，記錄最高分類別和分數。根據結果，你會把「不確定」的門檻設在多少？這是延伸練習，本次尚未實測。 |
| 49-MediaPipe 是什麼？建立環境與第一個範例 | /home/pi/ba5077-mediapipe-trixie-20261112, ba5077-mediapipe-trixie-20261112 | 49-MediaPipe 是什麼？建立環境與第一個範例.md:76 ／ 49-MediaPipe 是什麼？建立環境與第一個範例.md:3 | 2 段；2 個本機連結檔 | 本篇狀態**：在**目前 Trixie**（2026-11-12，Python 3.13）用 Thonny 建立 MediaPipe 1.2.2 與 CVZone 2.0.0 的環境，已實測；對一張 AI 生成虛構人物圖找到 1 隻手（21 點）、1 張臉（478 點），手勢判斷為 paper。這次執行是用同一個環境**從 SSH 啟動**；2026-11-16 在 Thonn；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 50-手勢偵測：手部 21 個特徵點 | 未列具名路徑 | — ／ 50-手勢偵測：手部 21 個特徵點.md:3 | 1 段；1 個本機連結檔 | 本篇狀態**：**目前 Trixie**（2026-11-12，MediaPipe 1.2.2、CVZone 2.0.0）：單張 AI 生成人物圖找到 1 隻手 21 點，判斷為 paper；相機對著沒有手的畫面連續 50 張，全部 0 隻手（19.06 FPS）。這兩項都是用新 49 的環境執行；2026-11-16 在 Thonny 按 Run 重跑兩項，單張圖結果相同，相；練習**：用步驟 1 的編號表，寫出判斷「大拇指朝上」的規則（提示：比較 4 號和哪一點的 y？手要怎麼擺？）。這是思考練習，本次尚未實測。 |
| 51-臉部網格：新版回傳 478 點 | 未列具名路徑 | — ／ 51-臉部網格：新版回傳 478 點.md:3 | 1 段；0 個本機連結檔 | 本篇狀態**：**目前 Trixie**（2026-11-12，MediaPipe 1.2.2、CVZone 2.0.0）：對一張 AI 生成虛構人物圖找到 1 張臉、**478 點**。這是新 49 的同一次執行，用同一個環境從 SSH 啟動；2026-11-16 在 Thonny 按 Run 重跑同樣是 478 點，附操作截圖。**舊環境**（Bookworm，MediaP；練習**：想一想，如果要做「眨眼偵測」，你會怎麼決定「閉眼」的門檻？要準備哪些測試資料，才能知道門檻設得好不好？這是思考練習，本次尚未實測。 |
| 52-兩隻手有多遠：CVZone 距離計算 | 未列具名路徑 | — ／ 52-兩隻手有多遠：CVZone 距離計算.md:3 | 1 段；1 個本機連結檔 | 本篇狀態**：**目前 Trixie**（2026-11-12，MediaPipe 1.2.2、CVZone 2.0.0）：把同一隻 AI 生成的手裁切、鏡像，拼成「兩隻手」的測試圖，找到 2 隻手各 21 點，兩根食指尖相距 228.0 像素；全白圖 0 隻手。這次是用新 49 的環境從 SSH 啟動；2026-11-16 在 Thonny 按 Run 重跑，結果相同，附操作；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 53-剪刀石頭布：把手勢變成遊戲 | 未列具名路徑 | — ／ 53-剪刀石頭布：把手勢變成遊戲.md:3 | 1 段；0 個本機連結檔 | 本篇狀態**：**只驗證了「布」**。目前 Trixie（2026-11-12，MediaPipe 1.2.2、CVZone 2.0.0）與舊環境（Bookworm，MediaPipe 0.10.9，Thonny）對同一張 AI 生成的張開手掌圖，都判斷為 paper。目前 Trixie 那次是用新 49 的環境從 SSH 啟動，2026-11-16 在 Thonny 按 Ru；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 54-找出圖中的文字框：EAST | 未列具名路徑 | — ／ 54-找出圖中的文字框：EAST.md:3 | 2 段；4 個本機連結檔 | 本篇狀態**：**目前 Trixie**（2026-11-12，新 11 的 OpenCV 環境、OpenCV 4.12.0）：下載 EAST 模型（SHA-256 與舊紀錄相同），對相機拍下的英文練習板找到 10 個文字框，全黑、全白圖都是 0 個框。這次是用同一個環境**從 SSH 啟動**；2026-11-16 在 Thonny 按 Run 重跑驗證步驟，同樣 10 個框；練習**：把 `detect_text` 的 `threshold` 從 `0.5` 改成 `0.9` 和 `0.2`，先預測框的數量會怎麼變，再執行比較。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 55-相機即時文字偵測：EAST | 未列具名路徑 | — ／ 55-相機即時文字偵測：EAST.md:3 | 1 段；2 個本機連結檔 | 本篇狀態**：用 Picamera2 拍一張影格、交給 EAST 找文字框，在**舊環境**（Bookworm）實測：影格 240 × 320，流程跑完；當時沒有保存相機畫面，也沒有記錄框數。**目前 Trixie** 只重測了新 54 的單張圖片部分（10 個框、空白圖 0 個框），相機這一步尚未在 Trixie 重跑。repo 唯一的「相機連續文字偵測」實測同時用了 Tes；練習**：在步驟 1 的程式最後加上印出框數和畫框存圖的程式碼，分別對著有字和沒字的畫面各拍 5 次，記錄框數。拍攝時注意不要拍到個人資訊。這是延伸練習，本次尚未實測，請以你實際得到的輸出為準。 |
| 56-看得到也讀得出：EAST 加 Tesseract | 未列具名路徑 | — ／ 56-看得到也讀得出：EAST 加 Tesseract.md:3 | 1 段；5 個本機連結檔 | 本篇狀態**：2026-11-16 帳號持有人在**目前 Trixie** 安裝了 Tesseract 5.5.0（英文與繁體中文語言資料 4.1.0），隨後用終端機（Python 3.13.5、OpenCV 4.12.0）重測**整張圖辨識、逐框辨識、繁體中文合成圖**，輸出與舊環境（Bookworm，2026-10-29，Thonny）完全相同；同日也在目前 Trixie ；這些是延伸練習，本次尚未實測，請以你實際得到的輸出為準。；從新 00 的導讀、架設 Raspberry Pi，到相機、OpenCV、YOLO、語言模型、MediaPipe，最後到文字辨識，本系列共 57 篇，每一篇都標明哪些在目前的系統實測過、哪些還沒有。還沒測的部分，正好是你可以接著動手的地方。回到新 00｜導讀，可以看到整個系列的地圖。 |

## Phase 1～2 草稿
00、11～15 已改寫。11～15 使用 ~/venvs/aiot-cv。第 13 章補列舉與取得影格的完整程式。其餘章保留基線。舊版全文與實測出處可從上述提交取回。
硬體驗證：本次 SSH 至上次登記設備逾時。14、15 的新程式尚待相機實機執行，三個環境及 Release wheel 包均待乾淨帳號驗收。

## 階段 A 現稿對照（115 學年 zh-TW）

依本機交接表對應 slug。程式欄是「與 repo 任一範例正文相符的 Python 區塊數／全章 Python 區塊數」，忽略檔案首尾空白。零段可屬操作課。未匹配的短片段也可能是互動練習。舊號欄是需人工判讀的行數。歷史 Bookworm 情境及來源見下方基線盤點，各章的新規格驗收均待實機。未連線 CMS。

|章|slug|現稿環境|/home/pi/ 次數|日期環境|舊號行|程式吻合|不存在的 repo 程式連結|
|---|---|---|---:|---|---:|---|---|
| 00 | ba5077-raspberry-pi-os-bookworm-vs-trixie | $HOME/wheels-cv-trixie-arm64, ~/venvs/aiot-cv, ~/venvs/aiot-edge, ~/venvs/aiot-yolo | 0 | — | 0 | 0/0 | — |
| 01 | ba5077-aiot-course-roadmap | — | 0 | — | 2 | 0/0 | — |
| 02 | ba5077-raspberry-pi-5-hardware-check | — | 0 | — | 2 | 0/0 | — |
| 03 | ba5077-raspberry-pi-network-linux-basics | — | 0 | — | 2 | 0/0 | — |
| 04 | ba5077-install-raspberry-pi-os-imager | — | 0 | — | 2 | 0/0 | — |
| 05 | ba5077-raspberry-pi-ssh-apache | opencv-course-env | 0 | — | 4 | 1/1 | — |
| 06 | ba5077-raspberry-pi-wayvnc-remote-desktop | — | 0 | — | 2 | 0/0 | — |
| 07 | ba5077-mobaxterm-x11-forwarding | — | 0 | — | 2 | 0/0 | — |
| 08 | ba5077-linux-terminal-commands | — | 0 | — | 2 | 0/0 | — |
| 09 | ba5077-nano-vi-text-editor | — | 0 | — | 2 | 0/0 | — |
| 10 | ba5077-qiv-image-viewer-apt | — | 0 | — | 2 | 0/0 | — |
| 11 | ba5077-thonny-opencv-virtual-environment | ch11-opencv-env, ~/venvs/aiot-cv | 0 | — | 0 | 1/1 | — |
| 12 | ba5077-first-python-thonny-opencv | ~/venvs/aiot-cv | 0 | — | 0 | 1/1 | — |
| 13 | ba5077-raspberry-pi-camera-rpicam-hello | ~/venvs/aiot-cv | 0 | — | 0 | 1/1 | — |
| 14 | ba5077-picamera2-capture-photo | ~/venvs/aiot-cv | 0 | — | 0 | 1/1 | — |
| 15 | ba5077-picamera2-opencv-frame | ~/venvs/aiot-cv | 0 | — | 0 | 1/1 | — |
| 16 | ba5077-rpicam-vid-picamera2-capture | /home/pi/opencv-course-env, opencv-course-env | 1 | — | 6 | 1/2 | — |
| 17 | ba5077-opencv-live-preview-recording | /home/pi/ba5077-camera-contrib-trixie-20261110 | 2 | ba5077-camera-contrib-trixie-20261110 | 4 | 0/1 | — |
| 18 | ba5077-opencv-grayscale-image | opencv-course-env | 0 | — | 2 | 1/1 | — |
| 19 | ba5077-opencv-draw-shapes | /home/pi/opencv-course-env | 1 | — | 2 | 1/1 | — |
| 20 | ba5077-opencv-fonts-text | /home/pi/opencv-course-env | 1 | — | 2 | 1/1 | — |
| 21 | ba5077-opencv-shapes-text-practice | /home/pi/opencv-course-env | 1 | — | 2 | 1/1 | — |
| 22 | ba5077-opencv-roi | /home/pi/ba5077-picamera2-opencv-trixie-20261109, /home/pi/myenv | 3 | ba5077-picamera2-opencv-trixie-20261109 | 4 | 3/3 | — |
| 23 | ba5077-opencv-contour-detection | /home/pi/ba5077-camera-contrib-trixie-20261110 | 1 | ba5077-camera-contrib-trixie-20261110 | 4 | 1/2 | — |
| 24 | ba5077-opencv-polygon-approximation | — | 0 | — | 6 | 2/2 | — |
| 25 | ba5077-opencv-convex-hull-defects | — | 0 | — | 4 | 1/2 | — |
| 26 | ba5077-opencv-hough-circles | — | 0 | — | 6 | 1/1 | — |
| 27 | ba5077-opencv-hsv-color-tracking | /home/pi/ba5077-camera-contrib-trixie-20261110 | 1 | ba5077-camera-contrib-trixie-20261110 | 3 | 0/1 | — |
| 28 | ba5077-opencv-frame-difference-motion | — | 1 | — | 6 | 2/2 | — |
| 29 | ba5077-opencv-mog-background-subtraction | — | 1 | — | 5 | 1/2 | — |
| 30 | ba5077-opencv-csrt-object-tracking | /home/pi/ba5077-camera-contrib-trixie-20261110 | 1 | ba5077-camera-contrib-trixie-20261110 | 3 | 0/1 | — |
| 31 | ba5077-sift-surf-orb-features | /home/pi/ba5077-camera-contrib-trixie-20261110 | 1 | ba5077-camera-contrib-trixie-20261110 | 4 | 1/1 | — |
| 32 | ba5077-opencv-feature-matching | — | 0 | — | 4 | 0/1 | — |
| 33 | ba5077-opencv-orb-matching | — | 0 | — | 4 | 0/1 | — |
| 34 | ba5077-opencv-panorama-stitching | /home/pi/opencv-course-env | 3 | — | 4 | 0/1 | — |
| 35 | ba5077-opencv-haar-face-detection | /home/pi/opencv-course-env | 1 | — | 2 | 1/1 | — |
| 36 | ba5077-opencv-lbph-face-recognition | /home/pi/ba5077-contrib-trixie-20261109 | 1 | ba5077-contrib-trixie-20261109 | 2 | 1/1 | — |
| 37 | ba5077-opencv-dnn-face-detection | opencv-course-env | 0 | — | 6 | 1/1 | — |
| 38 | ba5077-yolov4-tiny-object-detection | /home/pi/ba5077-camera-contrib-trixie-20261110, opencv-course-env | 1 | ba5077-camera-contrib-trixie-20261110 | 3 | 1/1 | — |
| 39 | ba5077-yolov8-coco-setup-training | /home/pi/ba5077-yolov8-cpu-trixie-20261110 | 1 | ba5077-yolov8-cpu-trixie-20261110 | 2 | 2/4 | — |
| 40 | ba5077-yolov8-image-detection | /home/pi/ba5077-yolov8-cpu-trixie-20261110 | 1 | ba5077-yolov8-cpu-trixie-20261110 | 2 | 1/1 | — |
| 41 | ba5077-yolov8-video-detection | — | 0 | — | 2 | 1/2 | — |
| 42 | ba5077-yolov8-camera-realtime | /home/pi/ba5077-yolo-camera-trixie-20261112 | 1 | ba5077-yolo-camera-trixie-20261112 | 2 | 1/3 | — |
| 43 | ba5077-picamera2-yolov8-realtime | — | 0 | — | 2 | 0/0 | — |
| 44 | ba5077-yolov8-image-video-realtime-comparison | — | 0 | — | 2 | 0/0 | — |
| 45 | ba5077-flask-yolo-web-stream | — | 0 | — | 1 | 1/2 | — |
| 46 | ba5077-ollama-raspberry-pi | — | 0 | — | 1 | 1/1 | — |
| 47 | ba5077-tflite-litert-image-classification | ba5077-litert-course-env | 0 | — | 1 | 1/2 | — |
| 48 | ba5077-mobilenet-camera-classification | ba5077-litert-camera-course-env | 0 | — | 1 | 2/2 | — |
| 49 | ba5077-mediapipe-setup | /home/pi/ba5077-mediapipe-trixie-20261112 | 1 | ba5077-mediapipe-trixie-20261112, supplement-cvzone-trixie-20261112 | 1 | 0/2 | — |
| 50 | ba5077-mediapipe-hand-landmarks | — | 0 | supplement-cvzone-trixie-20261112 | 1 | 1/1 | — |
| 51 | ba5077-mediapipe-face-mesh | — | 0 | supplement-cvzone-trixie-20261112 | 1 | 0/1 | — |
| 52 | ba5077-cvzone-hand-distance | — | 0 | — | 1 | 1/1 | — |
| 53 | ba5077-rock-paper-scissors-gesture | — | 0 | supplement-cvzone-trixie-20261112 | 1 | 0/1 | — |
| 54 | ba5077-east-text-detection | opencv-course-env | 0 | — | 1 | 2/2 | — |
| 55 | ba5077-east-camera-text-detection | — | 0 | — | 1 | 1/1 | — |
| 56 | ba5077-east-tesseract-ocr | — | 0 | — | 1 | 1/1 | — |

## 基線補充索引

章別環境包含文章中的相對名稱、教師路徑和日期名稱。舊標題與輸出可在基線提交查回。下表列出逐章比對筆記中關於移植與程式缺口的證據。


### 00

環境名稱：/home/pi/myenv、ba5077-camera-contrib-trixie-20261110、ba5077-contrib-trixie-20261109、ba5077-mediapipe-trixie-20261112、ba5077-picamera2-opencv-trixie-20261109、ba5077-yolo-camera-trixie-20261112、ba5077-yolov8-cpu-trixie-20261110、myenv、opencv-course-env。



### 01

環境名稱：無額外名稱。

- B：AIoT 資料流程圖（示意）、零件清點範例、產品規劃表、小組流程、AI 助理使用提醒、課後自我檢查。
- C：原文的課程模組有「Teachable Machine 訓練圖像分類模型」、「GitHub Copilot」、「商業模式畫布」、「每學期展示與市場化評估」。repo 只用「團隊合作、商業模式與成果展示」一句帶過，沒有提 Teachable Machine。部落格版保留 AI 工具輔助的說法；Teachable Machine 沒有對應的課，所以沒有寫。
- D：無。完成度屬「待核」，部落格版已標示。

### 02

環境名稱：無額外名稱。

- B：在目前 Trixie 查詢型號、架構、核心、Python 3.13.5、記憶體、儲存、系統版本，附截圖；並列 Bookworm 舊輸出做比較。
- C：原文的 Raspberry Pi 歷史、各型號用途、Full／推薦軟體／Lite 三種版本，以及課外學習資源。部落格版只保留 Desktop／Lite 的區分（三種版本移到新 04）。
- D：repo 排錯段原本把 Bookworm 的 Python 3.11.2 寫成本機結果，2026-11-12 已修正，部落格版依修正後內容寫。

### 03

環境名稱：無額外名稱。

- B：介面狀態、`localhost` 名稱解析、Linux 目錄查詢的實測和截圖；直連、Wi-Fi 加網路線並用的說明。
- C：原文的主體是 Windows、Linux、macOS、Android、iOS 五種作業系統的優缺點比較，以及「選擇作業系統的考量」。repo 版完全改寫成網路檢查，沒有這段比較。部落格版沿用 repo 主線，沒有補回（這段原文沒有實測根據，而且屬於一般知識）；新標題也改成貼近 repo 內容。
- D：原文標題是「網路基礎與作業系統」，內容卻幾乎只講作業系統；repo 版則以網路為主。直連網段的設定沒有實測（屬「待核」），部落格版已標示尚未實測。

### 04

環境名稱：無額外名稱。

- B：備用卡與備份提醒、目標裝置核對、開機後要分開驗證的項目、實測與操作指引的區分。
- C：原文建議 8 GB 以上、Class 10 的卡，以及首次開機精靈的語言、Wi-Fi、系統更新步驟。部落格版保留卡片建議並註明是原文說法；首次開機精靈的畫面，repo 沒有紀錄，沒有寫。
- D：repo 第 05 課的「與原文章的差異」寫「加入本次使用 Bookworm」，但同一篇正文寫目前機器是 Trixie。部落格版依正文寫。完成度屬「未完成」（燒錄與首次開機沒實測），部落格版已標示。

### 05

環境名稱：opencv-course-env。

- B：本機 HTTP 範例（Bookworm 和 Trixie 都有 Thonny 截圖）、Windows 跨裝置 HTTP（2026-11-10）、Apache 2.4.69 安裝與從 Windows 瀏覽器開啟（2026-11-11）、`active` 和 `enabled` 的差別、排錯表、停用與移除 Apache 的方法。
- C：原文的 `ping 8.8.8.8`、`sudo systemctl enable ssh`、`apt upgrade`、`sudo apt install vim`、`top`／`htop`、`kill`、`/etc/rc.local`、`sudo ufw allow 80`，以及子網路遮罩、路由器與交換器、DNS、FTP 等名詞。repo 沒有寫這些步驟，也沒有實測。部落格版把它們列在「原文提到、但這次沒有照做」，標為尚未實測。
- D：repo 的「與原文章的差異」前面說 Apache 已實測，後面兩條又說「Apache 仍未完成實測」，是不同日期留下的說法；部落格版依 2026-11-11 的實測寫。repo 的 Apache 瀏覽器截圖網址列有私人 IP，已列入[需上傳至網站的素材](./需上傳至網站的素材.md)。

### 06

環境名稱：無額外名稱。

- B：wayvnc 服務狀態、`*:5900`、`enable_auth`／`enable_pam`、`RFB 003.008` 的實測；Control Centre 與 raspi-config 兩種開啟方法；Windows Viewer 的選擇；排錯表；Raspberry Pi Connect 桌面分享、剪貼簿、中斷連線的實測截圖。
- C：原文的 `raspberrypi.local` 連線、手機 Viewer、畫質「自動調整」或「低影像品質」、`raspi-config` 的 Display Options → Resolution、啟用後 `sudo reboot`。repo 都沒有寫。部落格版把 `.local` 放進常見問題，標為「本教材沒有測試」；其他項目沒有寫。
- D：原文說 Pi OS「預設已安裝 VNC 伺服器」，但 repo 記錄舊機器（X11）跑的是 `vncserver-x11-serviced`，目前機器是 wayvnc。另見導讀關於 `各篇教材查核.md` 的矛盾。完成度屬「未完成」（帳密登入沒做），部落格版已標示。

### 07

環境名稱：無額外名稱。

- B：`xauth` 與 SSH 檢查、`X11Forwarding yes`、`ssh -Y` 取得 `DISPLAY=localhost:10.0`、Connect 狀態與遠端終端機的實測截圖、三種遠端方式比較、檢查順序。
- C：原文的 `xclock` 測試和 MobaXterm 的「Start X11 server at MobaXterm startup」設定。部落格版兩者都保留，並註明是原文說法、尚未實測。
- D：原文以 `xclock` 測試；repo 改用 `qiv` 或 `thonny`，但 `qiv` 要到原第 08 課（新 10）才安裝。部落格版有註明。完成度屬「未完成」，部落格版已標示。

### 08

環境名稱：無額外名稱。

- B：在獨立暫存目錄練習的腳本與輸出；2026-11-10 用 Connect 遠端終端機實測 `mktemp`、`mv`、`chmod`、`ls -l`、`grep`、`tar`、`cmp`、`df`、`ps`、`ping 127.0.0.1`，附 3 張截圖；改寫與刪除前的安全提醒。
- C：原文的 `ls -a`、`cd ..`、`rm`／`rm -r`、`chown`、`top`、`htop`（含 `sudo apt install htop`）、`kill`、`pkill`、`man`、`ping google.com`、`ssh`。repo 沒有實測，部落格版列為「尚未實測」。部落格版另外補上新 05 說好要解釋的 `sudo`、`apt`、`systemctl`、`hostname -I`。
- D：repo 開頭的 `Python 3.11.2` 輸出已標為 Bookworm（11-12 修正）。完成度屬「待核」，部落格版已標示。

### 09

環境名稱：無額外名稱。

- B：`command -v nano`／`vi`；nano 和 vi 各輸入一行、存檔、離開、用 `cat` 讀回，附 3 張截圖。截圖的主機名稱是 `raspberrypi`，和其他課的 `PR5` 不同。依完成度分類，這是 Bookworm 時期的紀錄，部落格版標為舊環境。
- C：原文提到 vi 的視覺模式，以及不存檔離開（`:q!`、nano 的 `Ctrl+X` 再按 `N`）。部落格版保留了離開方式；視覺模式、搜尋、復原沒有寫進操作步驟。
- D：**digithouse.net 上的原文，「常用指令」「常用快捷鍵」「vi 與 nano 的比較」三段只剩標題、內容是空的**（HTML 裡也沒有表格），應該是轉載時表格遺失了。部落格版自己整理了一張比較表。完成度屬「待核」，部落格版已標示。

### 10

環境名稱：無額外名稱。

- B：2026-11-11 從零安裝的完整輸出、三種確認方法、桌面開圖截圖、排錯表。
- C：原文的 `qiv -f`（全螢幕）、`qiv -m -d 3`（幻燈片）、開啟 `/usr/share/rpd-wallpaper/*`。部落格版列為「尚未實測」。
- D：repo 的開圖截圖是用 SSH 指定 `DISPLAY=:0` 啟動，不是學生在桌面手動輸入；部落格版已註明。舊的 2.3.3 紀錄來自另一台系統。

### 11

環境名稱：lesson14-trixie-env、opencv-course-env。

- B：Thonny 新建虛擬環境；固定版本的安裝腳本（setuptools 80.9.0、NumPy 2.2.6、opencv-python 4.12.0.88）；畫圖、存檔、開視窗；5 張截圖；排錯表。
- C：原文三種方法的步驟。部落格版改寫成一段「原文的三種安裝方法」，標為尚未實測，並提醒 `opencv-python` 和 `-headless` 不要裝在同一個環境。
- D：原文同時要求安裝 `opencv-python` 和 `opencv-python-headless`，但兩者都提供 `cv2`，會互相衝突（repo `各篇教材查核.md`）。

### 12

環境名稱：無額外名稱。

- B：一行問候 `print`、`sys.executable` 查直譯器（11-11 新增，未實測）；陣列練習的 Trixie 實測輸出（OpenCV 4.12.0）與截圖。
- C：原文的 Thonny 介紹（安裝、介面說明）。RP5 桌面已經內建 Thonny，部落格版沒有寫安裝步驟。
- D：repo 原本是「12 → 先做 14 → 回 12」；部落格版依決定點 1 改成新 11（安裝）在新 12 之前。

### 13

環境名稱：無額外名稱。

- B：`rpicam-hello --list-cameras` 列出 `imx708_wide`；Picamera2 取得 `(240, 320, 3)` 影格；實拍並校正的測試圖。
- C：原文的雙相機 `--camera 0`、`--camera 1`。部落格版列為尚未實測。
- D：repo 的輸出紀錄沒有標明是哪個系統（更新日期 2026-10-29）。完成度屬「未完成」（沒有接線照片），部落格版已標示並留了圖片預留位置。

### 14

環境名稱：/home/pi/myenv。

- B：Thonny 拍照存檔的程式、`try`／`finally`、工作目錄說明、`os.getcwd()` 找照片、實拍校正圖。
- C：無明顯遺漏。
- D：**repo 把本課列為「已做」，但拍照實測用的是 `/home/pi/myenv`（Bookworm），這個環境在目前 Trixie 已不存在。**部落格版標成「舊環境實測，目前 Trixie 尚未重新拍照」。

### 15

環境名稱：thonny-trixie-camera-contrib-env-20261110、thonny2-camera-env-test。

- B：取像、轉灰階的程式，形狀解讀，相機環境的建立步驟（Trixie，2026-11-10）。
- C：原文的 `libcamera-*` 命令示範、錄影與即時預覽（屬於新 16、17 的範圍）。
- D：**repo 把本課列為「已做」，但輸出與截圖來自 Bookworm**（repo 的教師備註也這樣寫）。部落格版已標示目前 Trixie 尚未重新執行。

### 16

環境名稱：/home/pi/opencv-course-env、opencv-course-env。

- B：`rpicam-vid` 錄 5 秒 1280 × 720（142 張、約 30 FPS）、`ffprobe` 檢查、Thonny 讀回 142 張（2026-11-11）；Picamera2 限時 Qt 預覽與重開（2026-11-10）；錄影排錯表。
- C：原文用 Picamera2 在 `while` 迴圈裡持續 `imshow`、按 `q` 結束；repo 改成限時預覽，連續顯示放到新 17。部落格版也沒有收原文這段迴圈。
- D：repo 的 Picamera2 單張影格輸出來自 `/home/pi/myenv`（舊環境，已不存在）；這部分已在新 13 處理，本篇不重複。錄影是從另一台電腦以 SSH 執行，不是在 Thonny；repo 第 13 課提到讀回用「第 14 課的 OpenCV 環境」，第 13 課預覽一節則寫「第 12 課的獨立 opencv-course-env」，指的是同一個 `opencv-course-env`，部落格版統一寫成新 11 建立的環境。

### 17

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110、/home/pi/lesson16。

- B：Thonny 按 Run 實測：跑滿 20 秒 202 張、10.1 FPS、讀回 202 張；按 `q` 停止 63 張、讀回 63 張（2026-11-11）。四個數字的判讀、排錯表。
- C：原文的 `resize` 到 400 寬、`flip` 鏡像、以 Esc 結束，以及模擬 `VideoCapture` 介面的 `PiCameraCapture` 類別，部落格版都沒有收。repo 的合成影格與 2026-10-29 終端機 12 影格紀錄是補充，部落格版也沒有收。
- D：沒有矛盾。成果圖中的 `lesson16-live-preview-20261111.png` 來自同一天較早以 SSH 啟動的那一次（靜止深色圓），圖說已標明。

### 18

環境名稱：opencv-course-env。

- B：`Path(__file__)` 找圖、`None` 檢查、存檔 `gray-output.png`、可調整大小的視窗；2026-11-10 Thonny 實測（675 × 1200）。
- C：原文結論提到「用滑桿調整灰階對比度」的延伸，repo 和部落格版都沒有寫。
- D：截圖是路徑修正前的程式（`/tmp` 暫存資料夾），與文中的 `__file__` 版本不同；圖說已標明。

### 19

環境名稱：/home/pi/opencv-course-env。

- B：目前 Trixie 的 Thonny 繪圖、存檔、視窗與關閉（2026-11-10）；多了矩形；座標與參數表。
- C：原文是 512 × 512 白色畫布、實心圓（線寬 `-1`）、旋轉 45 度的橢圓、多邊形頂點先 `reshape((-1, 1, 2))`。部落格版在步驟 4 說明這些差異，並把實心圓列為未實測的練習。
- D：沒有矛盾。

### 20

環境名稱：/home/pi/opencv-course-env。

- B：每行加字型名稱、可調整大小的視窗（初次測試視窗超出可視範圍）；2026-11-10 Thonny 實測。
- C：原文每種字型都用縮放 2、線寬 2；部落格版說明了差異，沒有重跑原文設定。
- D：沒有矛盾。繁體中文字的繪製兩邊都沒有驗證，部落格版寫成「不要假設能直接寫中文」。

### 21

環境名稱：/home/pi/opencv-course-env。

- B：實際畫出矩形、圓形和文字；2026-11-10 Thonny 實測與視窗截圖。
- C：原文只畫一行縮放 4 的黑色文字，其他圖形放在註解中；部落格版在步驟 3 說明。
- D：沒有矛盾。

### 22

環境名稱：/home/pi/ba5077-picamera2-opencv-trixie-20261109、/home/pi/myenv。

- B：合成圖 ROI、照片 ROI（指出固定座標切到蘋果左緣）、目前 Trixie 的 Thonny 即時固定 ROI（936 張，2026-11-10）。
- C：原文的 `resize` 到 400 × 300、`flip`、把 ROI 轉 HSV 再**貼回原圖**、以 Esc 結束；repo 和部落格版都沒有實測，部落格版在步驟 4 說明並列為挑戰練習。
- D：合成圖 ROI 的輸出來自 `/home/pi/myenv`（舊環境），照片 ROI 是終端機 `python3`；部落格版的本篇狀態已分開標示。

### 23

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110。

- B：可下載的校正素材 `shapes-board.png` 在目前 Trixie 的 Thonny 重現（3 個輪廓，2026-11-10）；舊環境的拍照＋透視校正流程與四個角座標；HSV 遮罩、開運算、面積門檻。
- C：原文的灰階＋高斯模糊＋Canny 找邊緣、原圖與結果並排顯示，部落格版在步驟 4 說明；repo 沒有 `coin.jpg`，沒有重跑。
- D：自行拍照的原始照片沒有公開，學生無法取得相同原圖；ZIP 下載步驟未在 RP5 瀏覽器重測。兩者部落格版都標示為尚未實測。

### 24

環境名稱：無額外名稱。

- B：用周長 2% 當誤差；校正素材上的圓、矩形、三角形得到 `[8, 4, 3]` 個頂點；合成方塊 4 個頂點。
- C：原文讀 `poly.png`、Canny＋膨脹、固定誤差 30 像素、印出矩形與六邊形簡化前後的點數；部落格版在步驟 4 說明，repo 沒有 `poly.png`。
- D：repo 的 Thonny 實測與截圖都是舊環境（`ba5077-contrib-20261029`，Python 3.11、OpenCV 4.11），目前 Trixie 尚未重跑；部落格版本篇狀態已標明。

### 25

環境名稱：無額外名稱。

- B：合成凹形（凸包 4 點、凹缺點 1 個）；校正素材凸包 16 點、深度大於 10 像素的凹缺點 1 個；深度除以 256 換成像素；Thonny 版固定讀校正圖。
- C：原文讀 `star.png`、先 `approxPolyDP` 簡化再算凸包，並畫出每個凹口的起訖線；部落格版在步驟 4 說明，repo 沒有 `star.png`。
- D：同新 24，Thonny 實測在舊環境；拍照校正模式是終端機紀錄。

### 26

環境名稱：無額外名稱。

- B：校正素材上找到 1 個圓 (186, 330)、半徑 128；參數表與漏抓／亂抓的說明。
- C：原文讀 `cup.jpg`、縮成 403 × 302、參數完全不同、原圖與結果並排；部落格版在步驟 4 說明，repo 沒有 `cup.jpg`。
- D：Thonny 實測在舊環境（截圖右下角 `ba5077-contrib-20261029`）。

### 27

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110。

- B：目前 Trixie 的 Thonny 相機實測 20.0 秒 1606 張、1606 次偵測、中心 x 40～558（2026-11-11）；`rpicam-still` 確認照；軌跡；排錯表。
- C：原文的縮放、翻轉、HSV 模糊、侵蝕＋膨脹、三張並排、Esc 結束，部落格版在步驟 5 說明；repo 的合成遮罩、六張合成色塊、2026-10-29 相機照片與六影格紀錄，部落格版沒有收。
- D：原文找不到夠大的輪廓時用 `continue` 跳過 `imshow`／`waitKey`，那段時間畫面不更新、按鍵無效；只在找到目標時三張並排，視窗寬度會變。repo 版固定兩張並排並一律更新。按 `q` 停止在本課沒有實測（寫法同新 17）。

### 28

環境名稱：/home/pi/ba5077-contrib-20261029。

- B：合成方塊差分 400 像素；相機短影片首末影格差分 10359 像素，並說明舊位置、新位置與影格編號都會變白。
- C：原文讀 `vtest.avi`、以第一張為背景逐張差分、模糊、侵蝕＋膨脹、找輪廓並框出面積大於 500 的區域；部落格版在步驟 4 說明，repo 沒有 `vtest.avi`。
- D：repo 第 26 課說「Trixie 同學沿用 Trixie 擴充環境」，但 Thonny 實測截圖是舊環境 `ba5077-contrib-20261029`；部落格版標成舊環境、目前 Trixie 尚未重跑。

### 29

環境名稱：/home/pi/ba5077-contrib-20261029。

- B：相機短影片 12 張跑 MOG，最後一張遮罩 3137 個前景像素，圓形呈新月狀、影格編號也被偵測；GMG 單張黑圖的建立測試。
- C：原文用 Picamera2 即時取像、縮放、翻轉、二值化、侵蝕＋大幅膨脹、找輪廓框出面積大於 200 的區域；部落格版在步驟 5 說明，沒有框選、沒有即時相機。
- D：**原文標題與說明是 MOG，程式其實建立 GMG**（`createBackgroundSubtractorGMG()`）。repo 的 MOG 影片實測在舊環境 `ba5077-contrib-20261029`，部落格版已標明。

### 30

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110。

- B：目前 Trixie 的 Thonny 影片追蹤 12 張、11 / 11 次更新成功，框的 x 從 218 移到 462（2026-11-10）；較早的相機 8 張、紅色遮罩自動找初始框的終端機紀錄；合成同一張影格的 API 測試。
- C：原文用 `cv2.selectROI` 讓使用者滑鼠框選目標；部落格版沒有實測，改用事先量好的初始框。
- D：原文迴圈沒有檢查 `ret`，影片讀完時 `frame` 是 `None`，接著呼叫 `update` 會出錯；repo 版讀不到就離開迴圈。

### 31

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110。

- B：共同程式用 `try` 跳過 SURF；目前 Trixie 的 SIFT 1320／1192 點、ORB 1200／1200 點；舊 nonfree 環境的 SURF 2108／2372 點。
- C：原文讀 `blox.jpg`、把四張（原圖、SIFT、SURF、ORB）拼成 2 × 2；repo 沒有 `blox.jpg`。
- D：repo 舊入門範例 `第31課.py` 直接建立 SURF，在目前 Trixie 第 4 行就停住；部落格版在步驟 4 說明並改用共同程式。

### 32

環境名稱：無額外名稱。

- B：SIFT 雙向檢查 567 組候選配對（目前 Trixie）；舊 nonfree 環境 SURF 579 組；合成圖自我配對 318 組。部落格版用結果圖說明前 30 組中的錯配。
- C：原文用 `knnMatch(k=2)` 加比例測試（0.55）篩選；repo 與部落格版都改用雙向檢查，比例測試沒有實測。repo 沒有 `box.png`／`box_in_scene.png`。
- D：沒有矛盾。

### 33

環境名稱：無額外名稱。

- B：ORB `nfeatures=1200`，兩張各 1200 點、432 組候選配對（目前 Trixie）；合成圖自我配對 453 組。
- C：原文畫前 10 組並縮放顯示；repo 沒有原文的兩張圖。
- D：原文說明寫「用 argparse 取得兩張輸入圖片的路徑」，程式卻直接寫死檔名，沒有用到 argparse。

### 34

環境名稱：/home/pi/lesson36、/home/pi/opencv-course-env。

- B：目前 Trixie 的 Thonny 拼接 OpenCV 官方測試照片 boat1～3，`status 0`、1269 × 531；boat1＋boat6 `status 1`（2026-11-11）；照片下載指令、狀態碼對照、排錯表。
- C：repo 的校正圖 PANORAMA／SCANS 比較與合成隨機影像拼接是補充，部落格版沒有收。
- D：輸入照片不是 RP5 相機拍攝；用相機自拍相鄰照片的延伸尚未實測。全景輸出圖來自沒有授權檔的測試資料（見第五批連結檢查）。

### 35

環境名稱：/home/pi/opencv-course-env。

- B：目前 Trixie 的 Thonny 黑圖 0 張、AI 生成素材 1 張（2026-11-10）；2026-11-11 改成讀程式所在資料夾後重跑，沒有另存截圖。
- C：原文的 `demo.jpeg`、`alt2` 模型和參數 `1.05`／`20` 沒有重跑。
- D：repo「與原文章的差異」仍寫「本機已驗證的絕對路徑與合成圖」，但正文已改成讀程式所在資料夾、用 AI 生成素材；部落格版依正文。

### 36

環境名稱：/home/pi/ba5077-contrib-trixie-20261109。

- B：目前 Trixie 的 Thonny 對 AI 生成素材跑「偵測 → 訓練 → 預測」，標籤 0、距離 0.0（2026-11-10）；部落格版說明這是同一張臉自我預測，不代表辨識效果。
- C：原文讀 100 張 `images/h0/*.pgm` 訓練、存成 `faces.data`，再即時辨識並以距離 50 為門檻；訓練照片沒附，即時辨識沒有重跑。
- D：原文訓練用 100 × 100、預測用 400 × 400，大小不一致。repo「與原文章的差異」仍寫「合成灰階矩陣」，正文主線已改成生成素材；部落格版依正文。

### 37

環境名稱：opencv-course-env。

- B：Thonny 下載兩個模型檔、單張 AI 生成素材 1 張臉、信心 0.967，都在舊環境（Python 3.11、OpenCV 4.11）；2026-11-16 目前 Trixie 以終端機重跑，SHA-256 與結果相同；同日在 Thonny 按 Run 重跑並補上截圖。
- C：原文用 Picamera2 即時取像、`dnn_DetectionModel`、顯示 FPS，部落格版改成單張並自己解析輸出；即時版本沒有重跑。
- D：沒有發現矛盾。

### 38

環境名稱：/home/pi/ba5077-camera-contrib-trixie-20261110、opencv-course-env。

- B：單張生成物件圖 banana 0.993、cup 0.991、apple 0.941（舊環境；2026-11-16 目前 Trixie 終端機與 Thonny 重跑結果相同，附 Thonny 截圖）；目前 Trixie 即時相機 70 張、59 張（沒有標籤）與 109 張（最後一張 cup、apple、banana，沒有截圖）。
- C：原文用 `dnn_DetectionModel` 直接 `detect`、每類隨機顏色；部落格版自己解碼 YOLO 輸出。原文的即時版本沒有重跑。
- D：沒有發現矛盾。

### 39

環境名稱：/home/pi/ba5077-yolov8-cpu-trixie-20261110。

- B：目前 Trixie 新建 CPU 環境（Ultralytics 8.4.208、PyTorch 2.15.0+cpu），COCO8 訓練 1 回合、`best.pt`／`last.pt` 存在、重新載入推論找到 umbrella、person、handbag（2026-11-10）；第一次沒指定 CPU 來源開始解析 CUDA 套件而中止。
- C：原文以完整 COCO `epochs=50, batch=16, imgsz=640` 訓練並 `model.val()`；本次沒有重做。
- D：repo 較早的 `myenv`（Python 3.11、Ultralytics 8.3.50）同時含不同 OpenCV 發行套件，repo 自己說明那不是乾淨安裝；部落格版只把它當成「載入類別名稱」的舊環境紀錄。

### 40

環境名稱：/home/pi/ba5077-yolov8-cpu-trixie-20261110。

- B：目前 Trixie 預訓練 `yolov8n.pt` 找到 cup 0.958、banana 0.93、apple 0.895（2026-11-10）；舊環境 apple 0.894，其他相同。
- C：原文存到 `results/detected_image.jpg`、用集合列出不重複類別，並有多張圖片的迴圈；多張版本沒有重跑。
- D：沒有發現矛盾。

### 41

環境名稱：無額外名稱。

- B：目前 Trixie 的 Thonny 合成平移影片 24 張、首尾各 3 個框、3.41 秒處理、讀回 24 張、播放 24 張（2026-11-10）；舊環境 4 張短片與 360 張重複影格（38.62 秒、9.32 張／秒）。
- C：原文的 `bikes.mp4` 沒有下載重跑；原文從影片讀 FPS 與尺寸、用 `XVID`，repo 改用 `MJPG` 並讀回檢查。
- D：沒有發現矛盾。repo 的四影格練習影片 `lesson42-input.avi` 檔名寫 42，實際在第 41 課開始使用。

### 42

環境名稱：/home/pi/ba5077-yolo-camera-trixie-20261112、ba5077-yolo-camera-trixie-20261112、myenv。

- B：目前 Trixie 環境建立（Thonny）、四張影格各 3 個框 2.1 FPS、20 秒預覽 162 張 8.08 FPS（從 SSH 啟動）；舊環境 Thonny 四張影格各 2 個框 2.84 FPS。
- C：原文的 USB 攝影機版本沒有測試。
- D：repo 第 42、43 課的準備段與 Trixie 結果完全相同（兩課共用一組程式）；部落格版把「接上相機」放新 42、「看懂速度與停止重開」放新 43，避免重複。

### 43

環境名稱：myenv。

- B：舊環境 Thonny 按 `q` 停止與重開（83 張、100 張）、兩分鐘預覽 867 張 7.22 FPS、再重開 96 張；目前 Trixie 的四張與 20 秒結果引用自新 42。
- C：原文用 `Ctrl + C` 中止的寫法沒有測試。
- D：原文中止時相機只有 `stop()` 沒有 `close()`。原文的環境建立方式（`--system-site-packages`、`RGB888`）和 repo 新版一致。

### 44

環境名稱：無額外名稱。

- B：repo 版改成整理前幾課的結果、練習區分播放 FPS 與處理速度、設計公平比較；沒有新實驗。
- C：原文的多張圖片迴圈與 PC 攝影機程式沒有測試。
- D：原文第 6 節「功能比較」只有標題，網頁上沒有表格內容。repo 第 44 課的比較表仍引用舊環境的相機結果（2 個框、2.84 FPS），沒有更新成 2026-11-12 的目前 Trixie 結果；部落格版兩者都列，並標明環境。

### 45

環境名稱：myenv。

- B：目前 Trixie 在新 39 環境裝 Flask 3.1.3，4 張預錄影格從另一台 Windows 電腦的瀏覽器看到（2026-11-10，從 SSH 啟動）；舊環境 Thonny 相機到 RP5 本機瀏覽器 150 張、兩分鐘 828 張 6.9 FPS。repo 程式限制單一觀看者、時間到自動關閉。
- C：原文的電腦攝影機版本沒有測試；目前 Trixie 的相機網頁串流尚未實測。
- D：原文的攝影機在程式開頭開啟、沒有釋放，多個分頁會同時搶攝影機。repo 記錄 Thonny 會自動多啟動一個 Flask 伺服器，相機範例因此改成在 `main()` 裡建立應用。

### 46

環境名稱：無額外名稱。

- B：目前 Trixie 用官方腳本安裝 0.40.16（先存檔再執行）、逐項確認程式／服務／API／模型清單、SmolLM2 135M 下載與回答（2026-11-11，終端機）；較早 0.9.0 系統的 Thonny API 下載與推論。
- C：原文的 TinyLlama、REST API `curl` 範例、`ollama run tinyllama --chat` 沒有重做。
- D：原文說 TinyLlama 約 400 MB，repo 較早系統上的 `tinyllama:latest` 約 637 MB。repo 的 Thonny API 範例在 0.9.0 上測，未在 0.40.16 重測。

### 47

環境名稱：ba5077-litert-course-env。

- B：目前 Trixie 的 Thonny 建立 LiteRT 2.3.0 環境、下載 MobileNetV1 量化模型、單圖分類前三名 Granny Smith、banana、custard apple（2026-11-10）；舊環境 `tflite_runtime` 2.14.0 同樣前三名。
- C：原文的 `TFLiteConverter` 模型轉換與量化沒有重做（需要 TensorFlow 與自己的模型）。
- D：原文的推論範例用不存在的 `model.tflite` 和假資料 `[[0.1, 0.2, 0.3]]`，無法直接執行。

### 48

環境名稱：ba5077-litert-camera-course-env。

- B：目前 Trixie 的 Thonny 相機 LiteRT 環境（`--system-site-packages`），關閉預覽 50 張 15.04 FPS、開預覽按 `q` 131 張、重開 50 張（2026-11-10）；舊環境全黑／全白負例、兩分鐘 2436 張 20.3 FPS。
- C：原文的 Edge TPU、float 模型建議沒有測試。
- D：原文沒有做色彩順序轉換就送進模型，並用 `/ 255.0` 換算信心度；模型的 `scale` 是 1/256。結束時沒有 `close()` 相機。

### 49

環境名稱：/home/pi/ba5077-mediapipe-trixie-20261112、ba5077-mediapipe-trixie-20261112、supplement-cvzone-trixie-20261112。

- B：目前 Trixie 的 Thonny 建立 MediaPipe 1.2.2＋CVZone 2.0.0 環境；單圖手 21 點、臉 478 點、paper（2026-11-12，SSH 以同一直譯器執行）；舊環境 0.10.9 臉 468 點。
- C：原文的 USB 攝影機即時範例沒有測試。
- D：原文說 FaceMesh 468 點；新版 Face Landmarker 是 478 點（多了虹膜各 5 點）。

### 50

環境名稱：supplement-cvzone-trixie-20261112。

- B：目前 Trixie 相機無手負例 50 張全 0（19.06 FPS）；舊環境 Thonny 無手負例 12.49 FPS。
- C：真人手勢的相機正例沒有測試（需要參與者）。
- D：原文設定 `RGB888` 後用 `COLOR_RGB2BGR` 轉換顯示畫面，卻把原始影格交給 MediaPipe；色彩順序前後不一致。結束時沒有 `close()` 相機。

### 51

環境名稱：supplement-cvzone-trixie-20261112。

- B：目前 Trixie 單圖臉 478 點（新 49 的同一次執行）；舊環境 Thonny 468 點與輪廓圖。
- C：原文的相機即時網格（`FACEMESH_TESSELATION`）沒有測試。
- D：原文標題與說明寫 468 點，但程式設了 `refine_landmarks=True`，舊版 API 在這個設定下就會回傳含虹膜的 478 點，前後不一致。

### 52

環境名稱：無額外名稱。

- B：目前 Trixie 鏡像雙手素材 2 隻手各 21 點、食指尖距離 228.0 像素、全白圖 0 隻手（SSH 執行）；舊環境 Thonny 227.0 像素。
- C：原文的相機即時雙手、手掌中心距離、`fingersUp()` 手指數沒有測試。
- D：沒有發現矛盾；原文算手掌中心、repo 算食指尖，兩者都是像素距離。

### 53

環境名稱：supplement-cvzone-trixie-20261112。

- B：只驗證到 paper（目前 Trixie 與舊環境都是同一張張開的手）。
- C：剪刀、石頭、相機即時判斷、勝負流程都沒有測試（需要真人）。
- D：原文用大拇指 `landmarks[4].x > landmarks[3].x` 判斷伸直，結果會隨左右手與畫面是否鏡像而相反，張開的手可能判不成 Paper；repo 規則不使用大拇指。

### 54

環境名稱：opencv-course-env。

- B：目前 Trixie 模型下載 SHA-256 一致、練習板 10 框、全黑全白 0 框（SSH 執行）；舊環境 Thonny 同樣結果並有截圖。
- C：原文的 `test.webp` 沒有附圖，沒有重跑。
- D：原文說「OpenCV 內建的 EAST 模型」，實際上要另外下載（原文後面也教了下載）。

### 55

環境名稱：無額外名稱。

- B：舊環境相機單張 240 × 320 影格送進 EAST，流程跑完；目前 Trixie 未重跑相機部分。
- C：只做 EAST 的連續相機預覽沒有單獨測試；repo 唯一的連續測試同時有 OCR，部落格版放在新 56。
- D：repo 補充 10 的「與原文章的差異」同時寫「本版先完成單張影格，不宣稱即時畫面已測」和「已另測限時即時相機整合」，前後說法不一致；部落格版以實際紀錄為準，連續測試歸到新 56。

### 56

環境名稱：無額外名稱。

- B：舊環境 Thonny 整張圖 OCR 5 行全對、逐框 OCR（`OPEN C`）、相機連續 15 張 25.86 秒、繁體中文合成圖 OCR 與缺字字型的教訓。2026-11-16 目前 Trixie 終端機重測整張圖、逐框、繁中三項，輸出完全相同；同日在 Thonny 按 Run 重跑三項並補上截圖。相機連續辨識未重測：EAST、Tesseract 與相機都已個別重測，沿用舊環境的連續辨識結果。
- C：繁體中文的相機即時辨識、真實街景沒有測試。
- D：原文延伸建議 `lang="chi_tra+eng"`，但安裝步驟沒有裝繁體中文語言資料。

## 發行備援

trixie-2026 在本次 git remote 標籤查詢中不存在。wheel 包上傳與三環境離線驗收待辦。教師可在目標架構、空的工作目錄執行下列指令製包，再交給學生測試。

~~~bash
for k in cv yolo edge; do
  "$HOME/venvs/aiot-$k/bin/python" -m pip wheel -r "$HOME/ba5077/requirements/requirements-$k.txt" -w "wheels-$k" || exit 1
  tar czf "wheels-$k-trixie-arm64.tar.gz" "wheels-$k"
done
~~~

## 教師 Clean-Room 驗收指令

使用一張乾淨的 Raspberry Pi OS Trixie 64 位元桌面系統、非 pi 帳號與接好的 CSI 相機。先把隨附的 phase12-review.bundle 放到該帳號的家目錄。在 Pi 的桌面終端機依序執行。第一段取得第 00 章及第 11～15 章的候驗稿。

~~~bash
set -e
test "$(id -un)" != pi
test "$(uname -m)" = aarch64
. /etc/os-release
test "$VERSION_CODENAME" = trixie
/usr/bin/python3 -c 'import sys; assert sys.version_info[:2] == (3, 13)'
sudo apt update
sudo apt install -y git curl python3-venv python3-picamera2 rpicam-apps thonny tesseract-ocr
git clone https://github.com/Samuel-ncu/BA5077-RP5-compatibility.git ~/ba5077
cd ~/ba5077 && git pull
git bundle verify ~/phase12-review.bundle
git fetch ~/phase12-review.bundle refs/heads/codex/phase12-review
git switch --detach FETCH_HEAD
python3 tools/check_phase2.py --remote
~~~

三組各從空環境開始。使用額外終端機執行下列整段，若失敗請記下第一個報錯的章號、指令和輸出。

~~~bash
set -e
cd ~/ba5077
for k in cv yolo edge; do
  test ! -e "$HOME/venvs/aiot-$k"
  bash "scripts/setup_$k.sh"
  grep -Fx 'include-system-site-packages = true' "$HOME/venvs/aiot-$k/pyvenv.cfg"
done
py="$HOME/venvs/aiot-cv/bin/python"
"$py" chapters/ch11-opencv-env/draw_circle.py
test -s "$HOME/aiot-circle.png"
"$py" chapters/ch12-first-opencv/first_image.py
rpicam-hello --list-cameras
rpicam-hello -t 3000
"$py" chapters/ch13-camera-check/check_camera.py
"$py" chapters/ch14-picamera2-photo/capture.py
"$py" chapters/ch15-camera-gray/read_frame.py
~~~

打開 Thonny，依第 00 章選 aiot-cv/bin/python，再依序開啟上表五個 .py 按 Run。記下實際直譯器與尺寸，開啟第 11 章的 PNG 與第 14 章印出的 JPEG。驗收重點依次是可見綠色圓圈、第一列第二個灰階值非零、640×480 相機影格、1920×1080 可讀照片、320×240 影格轉為單通道。完成後再執行第 14 章確認相機已釋放。

離線驗收另用一個乾淨非 pi 帳號。先備妥第 00 章的 apt 工具、教材及三個教師提供的相符 wheel 包，將壓縮包放在家目錄。可斷網後執行：

~~~bash
set -e
cd ~/ba5077
for k in cv yolo edge; do
  test ! -e "$HOME/venvs/aiot-$k"
  bash scripts/install_from_release.sh "aiot-$k" "$HOME/wheels-$k-trixie-arm64.tar.gz"
done
~~~

若 trixie-2026 已上傳，另在乾淨帳號執行相同指令並省略壓縮包參數，以檢查 Release 下載。將環境、實際輸出、Thonny 操作及離線安裝結果附在本節後，通過才改標 verified-trixie。

## 本次可重現的檢查

五支程式的語法、與正文的逐字同步、GitHub blob/raw 十個 HTTP 200 與 raw 內容比對均通過。五份 shell 腳本通過 bash -n。兩個歷史 RP5 位址的 SSH 連線均逾時，未取得新相機輸出。STYLE_GUIDE.md 正待教師提供範本。Phase 3 尚未開始。

## 第一批 01～05 候審

改寫前正文、Bookworm 備註、教師實測輸出與截圖引用可由提交 `cd213827611c850af2e4a083c8763d7bb430602e` 的五篇部落格稿取回。各章歷史證據另見上方基線索引。本批以 CMS 富文字候審資料核對標題、摘要及程式碼，第 04 章操作畫面依 Raspberry Pi 官方 Imager 文件核對。第 05 章本機 HTTP Python 範例另在開發機試跑。非 pi 帳號 Clean-Room、寫卡首次開機和跨設備連線待實機驗收。

## 第二批 06～10 候審

改寫前正文與歷史實測可由提交 `f3fc68544bf129ad7944b2694f7d137266640080` 及上方基線索引取回。06 的 WayVNC／Connect、07 的 MobaXterm X11 採官方文件核對介面，需課堂設備完成新版實機驗收。08～10 的新主線需要在 Raspberry Pi OS Trixie 非 pi 帳號驗收，舊實測不升級為 verified-trixie。

## 第三批 11～15 候審

依既有候驗稿拆分建置、匯入檢查、下載及運行步驟。五支 Python 檔沿用原候驗版。CMS 候審與原稿逐字比對指令。第 13～15 章新稿的相機結果與乾淨 Trixie 非 pi 帳號 Clean-Room 仍待驗收。

## 第四批 16～20 候審

改寫前各章與歷史證據可由提交 `4083021225f9ab5f74054809228a1d3f747e696c` 及基線索引查回。已整理六支範例，沿用既有錄影與繪製方法及 objects-board.png。第 16 章錄影選項參考 Raspberry Pi 官方 rpicam 文件。六支程式及文章／CMS 指令內容做靜態檢查。錄影、相機與顯示視窗待乾淨 Trixie 非 pi 帳號實機驗收。

## 第五批 21～25 候審

改寫前正文、截圖與原實機資料可從提交 `ff2f11c94a0c53663b0d72efef0e6556bb06f0bb` 或上方基線索引取回。新增九支整理後的範例，沿用 objects-board.png、shapes-board.png、concave-board.png。Windows Python 3.11 與臨時 OpenCV 4.12.0 無視窗版本執行八個非相機範例，確認 Shell 結果及九張 PNG 可解碼。第 21 章將顯示與等待函式替換成無動作只驗證存檔及輸出，未驗真實視窗。第 22 章即時 ROI 靜態核對 print，RP5 相機、正式視窗與乾淨 Trixie 非 pi 帳號尚待驗。

## 第六批 26～30 候審

改寫前教材及歷史輸出可從提交 `55320e217a82b9998c2ee81fa1af81baafeb9263` 和上方基線索引查回。本批六支範例沿用 shapes-board.png、lesson16-camera.avi 和相機測試頁。Windows Python 3.11、OpenCV 4.12.0 無視窗版本以既有素材跑五支非相機程式，Shell 文字及五張 PNG 通過。第 27 章即時追蹤只核對程式碼與輸出標籤，未重新拍攝。正式視窗、相機與乾淨 Trixie 非 pi 帳號待驗。

## 第七批 31～35 候審

改寫前教材、既有 RP5 證據與舊 SURF 建置可從提交 `a9aa1f68dcde5b83bb736f1cffd2e5318fa7e668` 及基線索引查回。沿用兩張校正圖、生成素材對準圖及 OpenCV 上游港口照片，未重新拍攝或生成。Windows Python 3.11、OpenCV contrib 4.12.0 無視窗環境，五支程式完成存圖與 Shell 輸出核對，六張結果圖可解碼。SURF 在該環境不可用。第 34 章另以練習副本啟用 CHECK_GAP，驗到相鄰三張狀態 0，重疊不足兩張狀態 1。第 35 章的顯示函式以無動作替代，只驗證 Shell 與檔案。RP5 真實視窗、Clean-Room 待驗。

## 第八批 36～38 候審

改寫前教材與既有 RP5 實測可從提交 `dec994696df8598e1436dae63dc180ac37c0cd27` 及本檔基線索引查回。沿用 facehand-board.png、objects-board.png 及原本模型來源。開發機重新取得的 5 個模型相關檔 SHA-256 全部符合原教材。Windows／Python 3.11／OpenCV contrib 4.12.0 無視窗環境檢查 3 個單張範例，Shell 文字和 3 個 PNG 均通過。第 36 章的視窗呼叫以無動作替代。第 38 章沿用原即時程式與前次相機證據，本輪未重新播放或取像。RP5 實際視窗與 Clean-Room 待驗。

## 第 9 批 Ch39～45 候審（2026-12-02）

改寫前七篇正文、Thonny 截圖、Bookworm 與既有 Trixie 的證據可由提交 b22e6f45d9ef4cf3e79aa2d9c138fe598cdc2a85 與本檔第 39～45 章索引取回。這批改用標準 aiot-yolo，共九支範例。第 44 章只整理前三種成果，第 45 章才啟動 Flask。沿用 objects-board.png、lesson42-input.avi 與既有結果圖片，沒有重拍或重做相機與模型測試。

開發機核對候審 JSON 的標題、摘要、slug 與 27 個程式碼區塊，對九支 Python 程式做語法檢查，對 Shell 指令做 bash -n。第 40、41、45 章另用 Windows／OpenCV 4.12.0／Flask 3.1.3，替換 YOLO 推論為測試替身，確認輸出 PNG 可解碼、AVI 讀回 24 張、localhost 收到四段 JPEG 並正常關閉。測試替身未用來驗收模型辨識、訓練或相機。標準 aiot-yolo 的乾淨 Trixie 安裝、Thonny GUI 與區網仍待 RP5 實機驗收。

## 第 10 批 Ch46～50 候審（2026-12-02）

改寫前的課文、截圖與 Bookworm／Trixie 紀錄可由 2f49cfdea8379cc370beb1a4a2374acc6bb084a3 和本檔第 46～50 章基線取回。第 46 章維持 Ollama 的 Pi 本機服務；第 47～50 章共用 aiot-edge。第 49、50 章採用 MediaPipe Tasks，從手／臉靜態圖延伸到手部 VIDEO 模式。沿用原有教材圖和上游模型，未重拍或重跑 RP5 的既有課程。

已核對五個上游下載網址、MobileNetV1 解壓後 SHA-256 與舊紀錄一致，以及 PyPI 的 LiteRT、MediaPipe aarch64 發行檔。Windows／Python 3.11.9／OpenCV 4.12.0／LiteRT 2.3.0／MediaPipe 1.2.2 實跑第 47、49 章靜態素材，第 47 章輸出前三項，第 49 章得到一手 21 點、一臉 478 點及可讀 PNG。第 48、50 章以既有影像代替相機並模擬 q，驗證實際模型可推論及程式停止路徑。第 46 章 Python 客戶端用模擬 API 回應核對請求與 Shell 輸出。乾淨 Trixie 的 aiot-edge 安裝、Thonny 操作、實體相機及新版 Ollama 操作待實機驗收。

候審 JSON 的分頁標題與主標題一致，摘要與首句分開，31 個程式碼區塊與原稿逐字一致。五支 Python 程式通過語法檢查，Shell 指令通過 bash -n。本批保留於本機候審。

## 最後一批 Ch51～56 編修與驗收（2026-12-02）

改寫前課文、操作截圖與 Bookworm／Trixie 紀錄見提交 9a994f0082fdf2831fedcdc16c6f6f10b184bde9 及本檔第 51～56 章基線。第 51～53 章使用 aiot-edge，沿用第 49 章的模型和 facehand-board.png。第 54～56 章切回 aiot-cv，沿用原教材的 text-board.png、繁中練習圖及 EAST 解碼函式。EAST 下載成功，SHA-256 與原教材一致。第 56 章保留英文逐框 OCR 主線，以單張輸入、編號結果圖及 Shell 文字做期末展示。

開發機以真實模型驗收 478 點臉部網格、雙手各 21 點與 228.0 像素、教材圖 paper 和一局勝負，以及 EAST 10 框。石頭、剪刀、未知手勢與勝負邏輯用測試座標核對。第 55、56 章即時路徑以現有文字板影像代替實體相機並模擬 q。第 56 章用 WSL Ubuntu 的 Tesseract 5.5.0 對裁切框執行真實英文 OCR，並讀出繁中教材圖的「樹莓派影像處理」。乾淨 RP5 Trixie 的 Thonny 操作、真實相機取景及新版即時流程保留實機驗收。

五項寫作自檢、七支 Python 語法及 Bash 語法通過。六篇候審稿的標題與摘要已核對，23 個程式碼區塊與 Markdown 逐字一致。Gemini 複查通過後，原稿已推送至 GitHub main，DigitHouse 繁中正式頁已上線。候審 JSON 與複查包作為本機審查紀錄保留。

## 2026-12-08 家目錄校正的相依項目

- **第 39 章 COCO8**：`train_coco8.py` 將 `datasets_dir` 設為本課的 `datasets/`，第一次訓練時由 Ultralytics 依 `coco8.yaml` 下載並展開資料集。`check_training.py` 讀取 `datasets/coco8/images/val/000000000036.jpg`。此 JPG 不在 Git；`git check-ignore -v --no-index` 對該路徑回傳 1，repo 內也找不到已追蹤的 `.gitignore`，因此目前沒有 repo 層級的 `datasets/` 排除規則。本次範圍是教材說明，排除規則留待後續決定。
- **第 40～45 章 Arial.ttf（待 RP5 離線實測）**：依 [Ultralytics 8.4.208](https://pypi.org/project/ultralytics/8.4.208/) 發行 wheel 靜態檢查。Ch 40、41、42、43、45 呼叫 `result.plot()`；Ch 44 是比較與驗收，沒有獨立呼叫。課堂的 OpenCV/NumPy 影像與英語 COCO 標籤走預設 `pil=False`，通常走 OpenCV 畫字，所以這些呼叫本身預期不會抓 `Arial.ttf`。`engine/results.py:584–590` 把 PIL 條件與類別傳給 `Annotator`。`utils/plotting.py:394–416` 在 PIL、PIL 影像或非 ASCII 標籤時可能進入字型載入。`utils/checks.py:444–470` 先查本機與設定快取，找不到才可能發出下載請求。英語預設為 `Arial.ttf`，非 ASCII 標籤會改查 Unicode 字型。另外 `data/utils.py:839` 在第 39 章訓練的資料集檢查階段會直接呼叫 `check_font()`，即使未走上述畫字路徑，也可能嘗試下載。第 39 章與第 40～45 章的冷快取離線行為均待 RP5 實測。
- **第 39 章資料集位置修正（2026-12-08，RP5 pr5，Ultralytics 8.4.208）**：舊版 `train_coco8.py` 在 `import ultralytics` 之後才 `settings.update(datasets_dir)`，但 Ultralytics 在匯入時就把 `DATASETS_DIR` 定為「當下工作資料夾/datasets」，所以第一次執行會把 COCO8 下載到 Thonny 的工作資料夾（實例：`~/ba5077-validation-20261116/lesson55/datasets`），`check_training.py` 因此找不到驗證圖。新版在匯入前 `os.chdir(folder)`，並印出、核對 `datasets folder:`。以 `/tmp` 暫時家目錄、從其他資料夾啟動做首跑比對：舊版重現問題，新版下載到本課 `datasets/`，`check_training.py` 偵測 3 個物件。同一次首跑也下載 `Arial.ttf` 到本課 `ultralytics-config/Ultralytics/`，所以第 39 章首跑需要網路已實測確認；第 40～45 章離線情境仍待測。
- **第 45 章加回相機版（2026-12-08，RP5 pr5，aiot-yolo）**：新增 `chapters/ch45-flask-yolo/stream_camera.py`（Picamera2 640×480 RGB888、只在開啟 `/stream` 時啟動相機、`finally` 釋放、同時只允許一個分頁、`--seconds` 預設 60）。以 `--port 5055 --seconds 15` 從另一台電腦經 Tailscale 開啟：首頁與串流 HTTP 正常，收到 85 張 JPEG、5.66 FPS，結尾有 `--frame--`，終端機印出 `camera released` 與 `server closed`。當時相機對著線材與螢幕背面，抽查影格沒有框；畫框沿用第 43 章 `result.plot()`。相機被 `rpicam-hello` 占用時實際錯誤為 `Camera __init__ sequence did not complete.`。Thonny 啟動與 Pi 本機瀏覽器畫面未另拍。
- **第 17～38 章不再依賴 `__file__`（2026-12-08，RP5 pr5）**：學生把程式貼進未存檔的 Thonny 分頁執行時出現 `NameError: name '__file__' is not defined`。24 支程式改用 `Path.home() / 'ba5077' / 'chapters' / '<本章資料夾>'`，四個 `beside this script` 錯誤訊息改為印出本課資料夾；19 篇文章的程式碼、單檔下載位置（改存本課資料夾）同步更新。`tools/check_lessons.py` 新增 `dunder_file_in_chapter_code` 規則。以暫時家目錄、從其他資料夾用 stdin 執行（沒有 `__file__`）驗證第 17、23、31 章：全部正常結束，輸出都在本課資料夾；第 17 章錄 20.1 秒 199 張並讀回。

### 重複的章節佔位資料夾

下列資料夾只含其已追蹤的 `.gitkeep`，另有同一章的正式程式目錄。以目錄完整名稱搜尋已追蹤內容，未找到文章、腳本或連結引用。刪除的只有佔位檔。

| 刪除的佔位目錄 | 對應的正式目錄 |
|---|---|
| `chapters/ch39-coco/` | `chapters/ch39-yolo-training/` |
| `chapters/ch40-detection/` | `chapters/ch40-yolo-image/` |
| `chapters/ch41-video-yolo/` | `chapters/ch41-yolo-video/` |
| `chapters/ch42-camera-yolo/` | `chapters/ch42-yolo-camera/` |
| `chapters/ch43-stream/` | `chapters/ch43-yolo-camera-workflow/` |
| `chapters/ch45-flask/` | `chapters/ch45-flask-yolo/` |
| `chapters/ch46-ollama/` | `chapters/ch46-ollama-local/` |
| `chapters/ch47-litert/` | `chapters/ch47-litert-image/` |
| `chapters/ch48-mobilenet/` | `chapters/ch48-litert-camera/` |
| `chapters/ch49-tasks/` | `chapters/ch49-mediapipe-image/` |
| `chapters/ch50-hands/` | `chapters/ch50-mediapipe-hands/` |
| `chapters/ch51-mesh/` | `chapters/ch51-face-mesh/` |
| `chapters/ch52-distance/` | `chapters/ch52-hand-distance/` |
| `chapters/ch53-game/` | `chapters/ch53-gesture-game/` |
| `chapters/ch54-east/` | `chapters/ch54-east-image/` |
| `chapters/ch55-live-east/` | `chapters/ch55-east-camera/` |
| `chapters/ch56-ocr/` | `chapters/ch56-east-ocr/` |

保留 `ch00-start`、`ch01-course`、`ch02-pi`、`ch03-network`、`ch04-imaging`、`ch06-vnc`、`ch07-x11`、`ch08-unix`、`ch09-editors`、`ch10-qiv`、`ch44-compare`。這 11 個目錄沒有另一份含實質內容的同章目錄，無法證明是重複佔位。
