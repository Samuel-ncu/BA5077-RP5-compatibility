# 00｜把課程帶回自己的 Pi

在 Raspberry Pi 5 的桌面打開「終端機」。今天先把教材放到自己的資料夾，再讓 Thonny 使用影像課的 Python。把下方指令區塊裡的內容複製到終端機，按 Enter 執行。

## 安裝系統工具

```bash
sudo apt update
sudo apt install -y git curl python3-venv python3-picamera2 rpicam-apps thonny tesseract-ocr
```

等畫面跑完，看到剛才可以輸入指令的提示符號，且沒有以 `E:` 開頭的錯誤，就可以繼續。若看到 `Temporary failure resolving`，先確認 Pi 能開啟網頁，再重跑這一格。

## 下載教材並確認資料夾

```bash
git clone https://github.com/Samuel-ncu/BA5077-RP5-compatibility.git ~/ba5077
cd ~/ba5077
ls chapters/ch13-camera-check
```

看到 `check_camera.py` 就表示找到教材了。若第一行說 `destination path ... already exists`，表示這個位置已有資料夾。若它是你先前下載的教材，直接用下面的更新指令。

**前面成功即可跳過。** 下次上課時，用這一格取得新版教材。把自己改過的練習另存一份，更新時比較容易保留自己的作品。

```bash
git -C ~/ba5077 pull
```

看到 `Already up to date.` 或列出本次更新的檔案就完成了。若出現 `not a git repository`，請確認選到原先用 Git 下載的資料夾。

## 今天要開哪一個 Python？

**今天只需要裝第一個，另外兩個等上到該章節再裝。**

| 章節 | 使用環境 | 用來做什麼 |
|---|---|---|
| 11～38、54～56 | `~/venvs/aiot-cv` | OpenCV、取像、文字辨識 |
| 39～45 | `~/venvs/aiot-yolo` | YOLO 物件偵測、Flask 網頁 |
| 47～53 | `~/venvs/aiot-edge` | LiteRT 影像分類、MediaPipe 手勢 |

**本次僅需執行第一項。** 為第 11 章安裝影像工具。腳本會讓 Python 讀得到前面安裝的相機工具。

```bash
bash ~/ba5077/scripts/setup_cv.sh
```

成功時，終端機最後一行會是你帳號下的 `venvs/aiot-cv/bin/python` 完整路徑。若看見 `No such file or directory`，先回到「下載教材並確認資料夾」，確認教材確實在 `~/ba5077`。

## 在 Thonny 選到剛裝好的 Python

到終端機印出路徑。這一格只會顯示文字，請先確認前一格已安裝成功。

```bash
echo "$HOME/venvs/aiot-cv/bin/python"
```

若帳號是 student，你會看到 `/home/student/venvs/aiot-cv/bin/python`。複製你自己畫面上的完整路徑。打開 Thonny，點右下角的直譯器名稱，選「設定直譯器」，在本機 Python 的執行檔欄按「瀏覽」。如果看不到 ~ 或找不到資料夾，貼入剛剛印出的完整路徑。確認選擇後，按工具列的紅色停止鍵。

在 Thonny 下方有 `>>>` 的 Shell 貼上這一行，再按 Enter：

```python
import sys; print(sys.executable)
```

它應該印出和終端機相同的路徑。如果看到 `/usr/bin/python3`，請再點一次右下角，選回剛剛複製的執行檔。

<!-- INSTRUCTOR_NOTE -->

## 以後上到 YOLO 和手勢課再看這裡

**前面成功即可跳過。** 第 39 章使用 YOLO 時，在 Pi 的終端機執行：

```bash
bash ~/ba5077/scripts/setup_yolo.sh
```

成功時最後一行以 `venvs/aiot-yolo/bin/python` 結尾。若下載逾時，確認網路後重跑同一格。

**前面成功即可跳過。** 上到第 47 章的輕量模型時才執行：

```bash
bash ~/ba5077/scripts/setup_edge.sh
```

成功時最後一行以 `venvs/aiot-edge/bin/python` 結尾。若下載逾時，確認網路後重跑同一格。

## 教室網路斷了，怎麼還原？

前面步驟都成功的話，這一段可以直接跳過，直接做最下面的動手找找看。

如果 Pi 已裝好系統工具、也已下載教材，只差 Python 套件，請用能上網的電腦開啟[課程 Releases](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/releases)，尋找 trixie-2026 的課堂包。若沒有對應附件，請向老師取得 Trixie、ARM64、Python 3.13 用的套件包。以今天的影像課為例，將 `wheels-cv-trixie-arm64.tar.gz` 用隨身碟複製到 Pi 的個人資料夾；student 帳號的完整檔名是 `/home/student/wheels-cv-trixie-arm64.tar.gz`。

```bash
bash ~/ba5077/scripts/install_from_release.sh aiot-cv "$HOME/wheels-cv-trixie-arm64.tar.gz"
```

最後看到自己的 `venvs/aiot-cv/bin/python` 路徑，就回到 Thonny 選取它。若顯示 `No such file or directory`，用檔案管理員確認壓縮包在個人資料夾，而且仍保有完整的 .tar.gz 檔名。

## 動手找找看

在 Thonny 選「檔案 → 開啟」，開啟第 11 章的 `draw_circle.py`。例如 student 的檔案在 `/home/student/ba5077/chapters/ch11-opencv-env/draw_circle.py`。看看編輯區分頁和右下角：哪一處告訴你要跑哪支程式？哪一處告訴你會用到哪個 Python？
