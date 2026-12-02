# 00｜把課程帶回自己的 Pi

這一章會帶你把教材下載到 Raspberry Pi 5、建立影像課用的 Python 環境，並讓 Thonny 選到同一個直譯器。

在 Pi 的桌面開啟終端機，執行下面這組指令。教材會放進你家目錄裡的 ba5077 資料夾。

```bash
sudo apt update
sudo apt install -y git curl python3-venv python3-picamera2 rpicam-apps thonny tesseract-ocr
git clone https://github.com/Samuel-ncu/BA5077-RP5-compatibility.git ~/ba5077
cd ~/ba5077
ls chapters/ch13-camera-check
```

看到 check_camera.py 就找到相機練習了。往後上課先執行 `cd ~/ba5077 && git pull`。把自己改的練習另存到家目錄的練習資料夾，更新課程時就能保留兩份。

## 今天要開哪一個 Python？

相機驅動跟著系統安裝，影像分析套件則跟著課程走。下表的腳本會在家目錄建立環境，並用 `--system-site-packages` 讓裡面的 Python 看得見系統相機套件。在乾淨的 Pi 上第一次安裝要等套件下載，請在上課前完成。

| 課程 | 終端機安裝指令 | Thonny 要用的環境 | 用途 |
|---|---|---|---|
| 11～38、54～56 | `bash ~/ba5077/scripts/setup_cv.sh` | `~/venvs/aiot-cv` | OpenCV、取像、OCR |
| 39～45 | `bash ~/ba5077/scripts/setup_yolo.sh` | `~/venvs/aiot-yolo` | CPU 推論、YOLO、Flask |
| 47～53 | `bash ~/ba5077/scripts/setup_edge.sh` | `~/venvs/aiot-edge` | LiteRT 與 MediaPipe Tasks |

00～10 主要使用系統工具。46 使用 Ollama 服務。準備第 11 章時，先在 Pi 的終端機執行這一行，等安裝結束再打開 Thonny。

```bash
bash ~/ba5077/scripts/setup_cv.sh
```

## 把 Thonny 接到剛建好的環境

在同一個終端機印出你的直譯器路徑，把輸出的整行複製起來。若你的帳號是 student，就會看到 /home/student/venvs/aiot-cv/bin/python。

```bash
echo "$HOME/venvs/aiot-cv/bin/python"
```

打開 Thonny，點右下角的直譯器名稱，選擇設定直譯器。在本機 Python 的執行檔欄選擇瀏覽，指定剛印出的 `bin/python`，確認後重啟後端。若檔案選擇器看不到家目錄縮寫，貼入腳本印出的完整路徑。

在 Thonny 的 Shell 輸入 `import sys; print(sys.executable)`。它應該指向你自己的 venvs 目錄。若執行相機範例時跳出 No module named picamera2，先確認直譯器路徑，再確認上面的 apt 指令已成功完成。

<!-- INSTRUCTOR_NOTE -->

## 教室網路斷了，怎麼還原？

用能上網的電腦開啟[課程 Releases](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/releases)，選 trixie-2026 版。以影像課為例，將 wheels-cv-trixie-arm64.tar.gz 透過隨身碟複製到 Pi 的家目錄。在已裝好系統工具、已取得教材的 Pi 上執行：

```bash
bash ~/ba5077/scripts/install_from_release.sh aiot-cv "$HOME/wheels-cv-trixie-arm64.tar.gz"
```

網路能連 GitHub 時，省略最後的檔案路徑即可讓腳本下載。YOLO 與 edge 請同時更換環境名稱和壓縮包名稱。若找不到對應附件，請向老師取得同版 Trixie、ARM64、Python 3.13 的課堂包。完成後回 Thonny 選擇該環境。

**動手找找看**　把第 11 章檔案開在 Thonny，對照編輯器顯示的檔名與右下角的直譯器，指出哪一個決定「要跑什麼」、哪一個決定「用哪些套件」。
