# 115 學年 zh-TW 課程 VPS 同步紀錄

2026-12-02 已透過 digithouse-vps 核對主機 vmi3431588 與 /opt/fortunetek/current/payload.config.ts。文章 collection 為 blog-posts，content 為 localized richText。站台使用 PostgreSQL，支援 zh-TW、en、ja，並啟用 fallback。後續原文匯出應指定 fallbackLocale: false，並核對租戶及唯一文件 ID。

| 章／slug | 來源 | 修改時間 | 備份 | 公開頁 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| 00／ba5077-raspberry-pi-os-bookworm-vs-trixie | 部落格版/00-導讀：從 Bookworm 到 Trixie，這套教材改了什麼.md（008ea70） | 2026-12-02 10:20:06 台北 | /root/ba5077-00-20261202T021813Z-wMbw/（db.dump、originals/） | HTTP 200、三個環境、兩個程式區塊及 Releases 連結可見 | 單篇授權先公開；實機驗收待辦 |
| 01～56（各 slug 見 STATUS.md 現稿對照） | 部落格版/NN-*.md | — | 同上 | 待驗 | 等待逐章驗收及第 00 章公開頁確認 |

本次只更新 blog-posts ID 298 的 zh-TW content。完整 PostgreSQL dump 已用 pg_restore -l 讀回目錄，另存 57 篇繁中原文與第 00 章 en、ja 原文。寫入後 Local API 回讀與預期相符，en、ja 標題與正文一致。
Gemini 網頁版無法直接抓取兩個網址，改提供瀏覽器讀取的 GitHub 原稿及正式頁文字完成審稿。意見：舊標題、摘要與新正文主題不同；環境表轉清單後不易複製指令；Thonny 段需提供第一個 setup 指令及非固定帳號路徑示例。審查對話：https://gemini.google.com/app/8d91452849e90ad2 。

2026-12-02 10:27:19 台北，第 00 章（slug 同上）依授權更新 zh-TW title、excerpt、content。來源為同一 00 稿，GitHub main 6932140fe52a7bfcb342e7e4032d7b9e0ee9779f；備份 /root/ba5077-00-review-Tyypjh35/db.dump、originals.tar。Local API 比對繁中三欄及英日三欄通過。Chrome 可見新 H1、摘要及獨立安裝與 echo 指令。瀏覽器分頁仍使用原 SEO 標題。新版網址及兩頁文字已送回同一 Gemini 對話；複查確認標題主題與操作順序改善，仍指出摘要與首段重複、環境對照清單及路徑措辭可再調整。此為文字複查，Clean-Room 狀態待驗。

2026-12-02，第 00 章更新繁中正文、摘要、SEO 標題及描述。來源為 GitHub main 3bc77ebd7038b0ba6a2caa90e0bf933333c4bcf9。發布前備份 /root/ba5077-00-final-jWLzinhQ/db.dump 與 originals.tar，pg_restore -l 及 tar 目錄檢查通過。正式頁 HTTP 200，HTML title 為「00｜把課程帶回自己的 Pi」，可見 9 個程式碼區塊，包含三個獨立的環境安裝指令。Local API 回讀核對英日標題、摘要、正文與 SEO 文字一致。原本的 SEO image 空欄表示在英日回讀有結構差異，逐欄比較未發現值變動。

2026-12-02，第 00 章公開繁中正文微調「灰框」用詞，對應 GitHub main e9fef13a87bbde63732f1eee57b66d4d66e9e420。發布前備份 /root/ba5077-00-wording-AACzeg6w/db.dump 與 originals.tar。正式頁與公開 raw 皆回傳 HTTP 200，九個程式碼區塊逐字一致。CMS 差異核對顯示繁中只有正文內容變動。英日回讀的空 SEO 圖片欄仍出現結構差，逐欄值相同。依本次決定，環境對照目前維持清單，CMS 表格待統一處理。

## 第 1 批 01～05

GitHub 來源：d93b6c791585ea682f4ff3f25f605f3cc85b07c5。2026-12-02 11:11～11:13 台北更新繁中標題、摘要、正文及 SEO。資料庫與五篇三語系原稿備份位於 /root/ba5077-batch1-fSlzUR5W/。第 05 章以 ssh -l 避開郵件遮蔽，修正前原文另存 before-05-fix.tar。CMS 回讀已比對英日內容與 SEO 欄位。

- 第 01 章 https://digithouse.net/blog/ba5077-aiot-course-roadmap?locale=zh-TW。HTTP 200，分頁標題與摘要一致，0 個指令區塊逐字一致。來源檔：部落格版/01-這門課要帶你做出什麼？BA5077 AIoT 課程地圖.md。
- 第 02 章 https://digithouse.net/blog/ba5077-raspberry-pi-5-hardware-check?locale=zh-TW。HTTP 200，分頁標題與摘要一致，7 個指令區塊逐字一致。來源檔：部落格版/02-認識你的小電腦：Raspberry Pi 5 與 Raspberry Pi OS.md。
- 第 03 章 https://digithouse.net/blog/ba5077-raspberry-pi-network-linux-basics?locale=zh-TW。HTTP 200，分頁標題與摘要一致，3 個指令區塊逐字一致。來源檔：部落格版/03-網路與作業系統入門：介面狀態、名稱解析與 Linux 目錄.md。
- 第 04 章 https://digithouse.net/blog/ba5077-install-raspberry-pi-os-imager?locale=zh-TW。HTTP 200，分頁標題與摘要一致，1 個指令區塊逐字一致。來源檔：部落格版/04-動手安裝 Raspberry Pi OS：用 Imager 燒錄與第一次開機.md。
- 第 05 章 https://digithouse.net/blog/ba5077-raspberry-pi-ssh-apache?locale=zh-TW。HTTP 200，分頁標題與摘要一致，7 個指令區塊逐字一致。來源檔：部落格版/05-讓 Pi 連上網路：IP、SSH 與第一個網頁伺服器.md。

## 第 2 批 06～10

GitHub 來源：32b09a9dfd63281de96ad662d4bff1d3eb0013ae。2026-12-02 11:19 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch2-VqyJSbDj/。CMS 回讀已比對英日欄位。第 08 章首段已說明有需要時才打包、解開並比對。

- 第 06 章 https://digithouse.net/blog/ba5077-raspberry-pi-wayvnc-remote-desktop?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，2 個指令區塊逐字一致。來源檔：部落格版/06-遠端看見 Pi 的桌面：wayvnc 與 VNC Viewer.md。
- 第 07 章 https://digithouse.net/blog/ba5077-mobaxterm-x11-forwarding?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，4 個指令區塊逐字一致。來源檔：部落格版/07-把 Pi 的視窗借到 Windows：MobaXterm 與 X11 轉發.md。
- 第 08 章 https://digithouse.net/blog/ba5077-linux-terminal-commands?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，14 個指令區塊逐字一致。來源檔：部落格版/08-終端機入門：最常用的 UNIX 指令.md。
- 第 09 章 https://digithouse.net/blog/ba5077-nano-vi-text-editor?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，5 個指令區塊逐字一致。來源檔：部落格版/09-在終端機裡改檔案：nano 與 vi.md。
- 第 10 章 https://digithouse.net/blog/ba5077-qiv-image-viewer-apt?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，5 個指令區塊逐字一致。來源檔：部落格版/10-用 qiv 在終端機開圖片（順便學 apt 安裝）.md。

## 第 3 批 11～15

GitHub 來源：0164735cd5f122398e5b02cd9cdde089595d8538。2026-12-02 11:26 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch3-CkoyRdEC/。CMS 已比對英日欄位。

- 第 11 章 https://digithouse.net/blog/ba5077-thonny-opencv-virtual-environment?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，4 個指令區塊逐字一致。來源檔：部落格版/11-在 Thonny 準備 OpenCV 工具箱：虛擬環境與安裝.md。
- 第 12 章 https://digithouse.net/blog/ba5077-first-python-thonny-opencv?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/12-第一支 Python 程式：Thonny 與 OpenCV 初體驗.md。
- 第 13 章 https://digithouse.net/blog/ba5077-raspberry-pi-camera-rpicam-hello?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，5 個指令區塊逐字一致。來源檔：部落格版/13-接上相機模組並確認它活著：rpicam-hello.md。
- 第 14 章 https://digithouse.net/blog/ba5077-picamera2-capture-photo?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/14-用 Picamera2 拍一張照片並存檔.md。
- 第 15 章 https://digithouse.net/blog/ba5077-picamera2-opencv-frame?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/15-相機畫面變成數字：Picamera2 加 OpenCV 讀一張影格.md。

## 第 4 批 16～20

GitHub 來源：f8199a1fe1e3a29a091ded79b95a1cf5f16adbad。2026-12-02 11:53 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch4-aaFIEG7Z/。第 17 章 Shell 存檔訊息已核對。CMS 已比對英日欄位。

- 第 16 章 https://digithouse.net/blog/ba5077-rpicam-vid-picamera2-capture?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，6 個指令區塊逐字一致。來源檔：部落格版/16-兩種取像路線：rpicam-vid 錄影與 Picamera2 擷取.md。
- 第 17 章 https://digithouse.net/blog/ba5077-opencv-live-preview-recording?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/17-邊看邊錄：即時預覽、錄影與讀回.md。
- 第 18 章 https://digithouse.net/blog/ba5077-opencv-grayscale-image?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/18-讀一張圖並轉成灰階.md。
- 第 19 章 https://digithouse.net/blog/ba5077-opencv-draw-shapes?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/19-在畫布上畫線、圓、橢圓與多邊形.md。
- 第 20 章 https://digithouse.net/blog/ba5077-opencv-fonts-text?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/20-把字寫上去：OpenCV 的八種字型.md。

## 第 5 批 21～25

GitHub 來源：416c929de078146a98fbdb3de31ee467530ac72e。2026-12-02 11:59 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch5-W89RLFl7/。CMS 已比對英日欄位。

- 第 21 章 https://digithouse.net/blog/ba5077-opencv-shapes-text-practice?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/21-綜合練習：圖形加文字.md。
- 第 22 章 https://digithouse.net/blog/ba5077-opencv-roi?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，5 個指令區塊逐字一致。來源檔：部落格版/22-只處理畫面的一塊：ROI.md。
- 第 23 章 https://digithouse.net/blog/ba5077-opencv-contour-detection?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/23-找出物體的外框：輪廓偵測.md。
- 第 24 章 https://digithouse.net/blog/ba5077-opencv-polygon-approximation?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，4 個指令區塊逐字一致。來源檔：部落格版/24-把輪廓簡化成多邊形.md。
- 第 25 章 https://digithouse.net/blog/ba5077-opencv-convex-hull-defects?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，4 個指令區塊逐字一致。來源檔：部落格版/25-凸包與凹缺點.md。

## 第 6 批 26～30

GitHub 來源：a89fa731c02d747867770a8dd31ea4333a285532。2026-12-02 12:06 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch6-La9cu2A4/。CMS 已比對英日欄位。

- 第 26 章 https://digithouse.net/blog/ba5077-opencv-hough-circles?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/26-找圓形：霍夫圓偵測.md。
- 第 27 章 https://digithouse.net/blog/ba5077-opencv-hsv-color-tracking?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/27-跟著顏色走：HSV 紅色偵測與框選.md。
- 第 28 章 https://digithouse.net/blog/ba5077-opencv-frame-difference-motion?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，4 個指令區塊逐字一致。來源檔：部落格版/28-前後兩張哪裡不一樣：影格差分找移動物體.md。
- 第 29 章 https://digithouse.net/blog/ba5077-opencv-mog-background-subtraction?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/29-讓背景自己學：MOG 背景減法.md。
- 第 30 章 https://digithouse.net/blog/ba5077-opencv-csrt-object-tracking?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/30-框住一個目標一路跟：CSRT 追蹤器.md。

## 第 7 批 31～35

GitHub 來源：feaa10266040b3b5918d654ac109d53b9eb987b6。2026-12-02 16:39 台北更新繁中標題、摘要、正文及 SEO。資料庫、五篇原文及英日快照備份位於 /root/ba5077-batch7-WrWPRrBH/。CMS 已比對英日欄位。

- 第 31 章 https://digithouse.net/blog/ba5077-sift-surf-orb-features?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/31-影像的指紋：SIFT、SURF、ORB 比一比.md。
- 第 32 章 https://digithouse.net/blog/ba5077-opencv-feature-matching?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/32-兩張圖怎麼對起來：特徵匹配.md。
- 第 33 章 https://digithouse.net/blog/ba5077-opencv-orb-matching?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/33-免授權的選擇：ORB 偵測與匹配.md。
- 第 34 章 https://digithouse.net/blog/ba5077-opencv-panorama-stitching?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，7 個指令區塊逐字一致。來源檔：部落格版/34-把相鄰照片接成全景.md。
- 第 35 章 https://digithouse.net/blog/ba5077-opencv-haar-face-detection?locale=zh-TW。HTTP 200，分頁標題與摘要符合稿件，3 個指令區塊逐字一致。來源檔：部落格版/35-找出臉在哪裡：Haar 臉部偵測.md。

## 第 8 批 36～38

2026-12-02 16:44 台北。GitHub 來源 93e14ed130c40da644c9277fce87460657204594。資料庫、繁中原文與英日欄位快照備份位於 /root/ba5077-batch8-D4YUDaYS/。CMS 回讀驗證三篇，英日欄位一致。
- 第 36 章 https://digithouse.net/blog/ba5077-opencv-lbph-face-recognition?locale=zh-TW。HTTP 200、分頁標題與摘要一致，3 個指令與程式碼區塊逐字一致。來源檔為 部落格版/36-認出是誰的臉：LBPH 臉部辨識.md。
- 第 37 章 https://digithouse.net/blog/ba5077-opencv-dnn-face-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致，5 個指令與程式碼區塊逐字一致。來源檔為 部落格版/37-改用神經網路找臉：OpenCV DNN.md。
- 第 38 章 https://digithouse.net/blog/ba5077-yolov4-tiny-object-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致，7 個指令與程式碼區塊逐字一致。來源檔為 部落格版/38-第一個物件偵測器：YOLOv4-tiny.md。

## 第 9 批 39～45

2026-12-02 16:56–16:57 台北。GitHub 來源 a0a2ce46db60902227dac502da6f6a39ec38d0d8。資料庫與七篇繁中原文及英日欄位快照備份位於 /root/ba5077-batch9-SVe1ujBt/。先驗第 39 章，再同步其餘六章。Payload 回讀確認英日欄位一致。

- 第 39 章 https://digithouse.net/blog/ba5077-yolov8-coco-setup-training?locale=zh-TW。HTTP 200、分頁標題與摘要一致、8 個程式碼區塊逐字一致。來源檔為 部落格版/39-YOLOv8 與 COCO：建立環境、訓練一回合.md。
- 第 40 章 https://digithouse.net/blog/ba5077-yolov8-image-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/40-用 YOLOv8 偵測一張圖.md。
- 第 41 章 https://digithouse.net/blog/ba5077-yolov8-video-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致、4 個程式碼區塊逐字一致。來源檔為 部落格版/41-用 YOLOv8 偵測一段影片.md。
- 第 42 章 https://digithouse.net/blog/ba5077-yolov8-camera-realtime?locale=zh-TW。HTTP 200、分頁標題與摘要一致、4 個程式碼區塊逐字一致。來源檔為 部落格版/42-YOLOv8 接上相機：即時偵測.md。
- 第 43 章 https://digithouse.net/blog/ba5077-picamera2-yolov8-realtime?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/43-Picamera2 加 YOLOv8 的完整即時流程.md。
- 第 44 章 https://digithouse.net/blog/ba5077-yolov8-image-video-realtime-comparison?locale=zh-TW。HTTP 200、分頁標題與摘要一致、1 個程式碼區塊逐字一致。來源檔為 部落格版/44-圖片、影片、即時三種做法總比較.md。
- 第 45 章 https://digithouse.net/blog/ba5077-flask-yolo-web-stream?locale=zh-TW。HTTP 200、分頁標題與摘要一致、6 個程式碼區塊逐字一致。來源檔為 部落格版/45-把偵測畫面搬上網頁：Flask 加 YOLO.md。

## 第 10 批 46～50

2026-12-02 17:07 台北。GitHub 來源 64ab81a8fe268976a2491af48c71f62e12c271ed。資料庫、繁中原文與英日欄位快照備份位於 /root/ba5077-batch10-5tB5752h/。先公開驗證第 46 章，再同步其餘四章。Payload 回讀確認英日欄位一致。

- 第 46 章 https://digithouse.net/blog/ba5077-ollama-raspberry-pi?locale=zh-TW。HTTP 200、分頁標題與摘要一致、12 個程式碼區塊逐字一致。來源檔為 部落格版/46-在 Pi 上跑語言模型：安裝 Ollama.md。
- 第 47 章 https://digithouse.net/blog/ba5077-tflite-litert-image-classification?locale=zh-TW。HTTP 200、分頁標題與摘要一致、9 個程式碼區塊逐字一致。來源檔為 部落格版/47-輕量模型入門：TensorFlow Lite／LiteRT.md。
- 第 48 章 https://digithouse.net/blog/ba5077-mobilenet-camera-classification?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/48-相機即時影像分類：MobileNetV1.md。
- 第 49 章 https://digithouse.net/blog/ba5077-mediapipe-setup?locale=zh-TW。HTTP 200、分頁標題與摘要一致、6 個程式碼區塊逐字一致。來源檔為 部落格版/49-MediaPipe 是什麼？建立環境與第一個範例.md。
- 第 50 章 https://digithouse.net/blog/ba5077-mediapipe-hand-landmarks?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/50-手勢偵測：手部 21 個特徵點.md。

## 最後一批 51～56

2026-12-02 台北。GitHub 來源 6b24da73e414a2839404c94b17e3b56c8b3612ba。資料庫、六篇繁中原文與英日欄位快照備份位於 /root/ba5077-batch11-9M66yxub/。先發布並核對第 51 章，22:13 同步第 52～56 章。其餘五篇 Payload 回讀核對英日欄位一致。

- 第 51 章 https://digithouse.net/blog/ba5077-mediapipe-face-mesh?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/51-臉部網格：新版回傳 478 點.md。
- 第 52 章 https://digithouse.net/blog/ba5077-cvzone-hand-distance?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/52-兩隻手有多遠：CVZone 距離計算.md。
- 第 53 章 https://digithouse.net/blog/ba5077-rock-paper-scissors-gesture?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/53-剪刀石頭布：把手勢變成遊戲.md。
- 第 54 章 https://digithouse.net/blog/ba5077-east-text-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致、6 個程式碼區塊逐字一致。來源檔為 部落格版/54-找出圖中的文字框：EAST.md。
- 第 55 章 https://digithouse.net/blog/ba5077-east-camera-text-detection?locale=zh-TW。HTTP 200、分頁標題與摘要一致、2 個程式碼區塊逐字一致。來源檔為 部落格版/55-相機即時文字偵測：EAST.md。
- 第 56 章 https://digithouse.net/blog/ba5077-east-tesseract-ocr?locale=zh-TW。HTTP 200、分頁標題與摘要一致、9 個程式碼區塊逐字一致。來源檔為 部落格版/56-看得到也讀得出：EAST 加 Tesseract.md。

## 第 00 章固定 Trixie 映像

2026-12-03 09:31 台北。更新繁中正文，GitHub main 來源 f61dec86adec187e70667a2167abf10f19c7993a，備份位於 /root/ba5077-00-pinned-BOgq7xYL/。正式頁 HTTP 200，分頁標題與摘要一致，12 個程式碼區塊逐字一致。已核對官方固定映像與 BA5077 v1.0.0 Release 連結。

映像已在同一個 VPS 備份目錄保存，檔名為 2026-12-02-raspios-trixie-arm64.img.xz，大小 1183360672 bytes，SHA-256 為 8a224ffdf4c755418d74419a0e5a3a73e3017f546e4d8af1b95a0696fdb240b5。GitHub v1.0.0 Release 提供固定官方下載連結與 .sha256 校驗附件。官方 SBOM 中的 RealVNC Server 與 Widevine 公開再散布條件未確認，原始映像保留於 VPS 的非公開備份。沒有用這份映像重灌 RP5。

## 家目錄路徑校正（52 篇）

2026-12-08 09:13 台北。來源為 GitHub 分支 codex/home-path-fix，commit 4481928（含 ac22d9d、7a3caec、6e4f0fb、1457cfb、15924d9）。範圍是 00、03、05、08～56 共 52 篇（ID 298、301、303、306～354），只更新繁中 content；標題、摘要、SEO 與英日內容不動。01、02、04、06、07 沒有變更，未更新。

- 轉換：用 tools/md2lexical.py 分別轉換修正前（cc5d6d5）與修正後稿件。兩版的標題、摘要、SEO 完全相同，只有正文不同。
- 寫入前核對：52 篇線上繁中正文與修正前轉換結果逐節點相同，確認這次只會帶入路徑修正。
- 備份：/root/ba5077-homepath-FOgOlUkQ/。db.dump 為完整 PostgreSQL dump，pg_restore -l 讀回 5815 行目錄；originals.tar 含 52 篇的繁中原文與英日快照。更新腳本、兩份轉換結果與 apply.log 也放在同一資料夾。
- 試行：先更新第 08 章，公開頁 HTTP 200，顯示 `cd "$HOME/ba5077-ch08-a1B2c3"` 與新說明，舊句「剛才顯示的路徑」「展開後的完整路徑」已消失。
- 批次：其餘 51 篇 09:13 更新完成。每篇寫入後回讀：繁中正文與新稿一致，標題、摘要、slug、發布狀態、SEO 未變，英日標題、摘要、正文、SEO 與備份一致。
- 公開頁：52 篇 https://digithouse.net/blog/<slug>?locale=zh-TW 全部 HTTP 200，舊句 0 處，每篇都看得到 `echo $HOME` 說明。
- 待辦：檔案管理員 Ctrl+L 與 Thonny 選檔視窗是否接受 `~` 尚待 RP5 實測；分支尚未合併 main。

### NAS 備份（2026-12-08 09:24 台北）

NAS 的網站資料庫都沒有 115 Trixie 文章：fortunetek-nas-staging 只有 2026-09-09 的 135 篇舊文（含 114 Bookworm 系列），fortunetek-nas-production-like 沒有文章。production-like 的程式停在 migration 51（20260816），VPS 資料庫已到 77（20261126），直接還原會與程式結構不符，所以這次沒有改動 NAS 任何網站或資料庫。

改為把修正後的 VPS 完整資料庫備份存到 NAS：`~/digithouse-backups/vps-20261208-homepath/db-after-homepath-20261208.dump`（NAS 帳號 samuel）。VPS 端同檔位於 /root/ba5077-homepath-FOgOlUkQ/。兩端 SHA-256 皆為 56ed0920a656ebd5ca9c0f052f5f2b97aed083ccd107a362c5f4443f5833bd2b，NAS 端 pg_restore -l 讀回 5815 行。若之後要讓 NAS 網站顯示新文章，需先把 production-like 升級到與 VPS 相同版本的程式，再還原這份備份。

## 第 39 章 COCO8 下載位置修正

2026-12-08 09:38 台北。來源 GitHub main 3c93b94。只更新 ba5077-yolov8-coco-setup-training（ID 337）的繁中 content：`train_coco8.py` 改為匯入 Ultralytics 前先切到本課資料夾，並說明第一次執行需下載 COCO8 與 Arial.ttf。寫入前線上正文與 fcb03b2 版本轉換結果相同；標題、摘要、SEO 不變。備份 /root/ba5077-ch39-datasets-KRlwWWQc/（db.dump，pg_restore -l 5815 行；originals.tar 含繁中與英日快照）。寫入後回讀正文一致，英日欄位與備份相同；公開頁 HTTP 200，可見 `os.chdir(folder)` 與 `datasets folder:`。RP5 首跑比對見 STATUS.md。

## 第 45 章加回相機版

2026-12-08 10:14 台北。來源 GitHub main 87aa876。只更新 ba5077-flask-yolo-web-stream（ID 343）的繁中 content：在影片版之後加上 `stream_camera.py` 相機即時串流步驟與單檔下載。寫入前線上正文與前一版轉換結果相同；標題、摘要、SEO 不變。備份 /root/ba5077-ch45-camera-2qQbtSWT/（db.dump，pg_restore -l 5815 行；originals.tar 含繁中與英日快照）。寫入後回讀正文一致，英日欄位與備份相同；公開頁 HTTP 200，可見「換成相機即時畫面」段落與程式碼。RP5 實測見 STATUS.md。

## 第 17、18、22～38 章不再依賴 `__file__`

2026-12-08 10:25 台北。來源 GitHub main e42ffe3。更新 19 篇（ID 315、316、320～336）的繁中 content：程式改用 `Path.home()` 指向本課資料夾，單檔下載改存本課資料夾。寫入前 19 篇線上正文都與 f3bd939 版本轉換結果相同；標題、摘要、SEO 不變。備份 /root/ba5077-no-dunder-file-pMf2IXCJ/（db.dump，pg_restore -l 5815 行；originals.tar 含繁中與英日快照；apply.log）。先試第 17 章，再批次 18 篇；每篇回讀正文一致，英日欄位與備份相同。19 個公開頁 HTTP 200，已無 `__file__` 與 `beside this script`。
