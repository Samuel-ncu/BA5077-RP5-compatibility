# AGENTS.md — BA5077 AIoT 實作教材（Raspberry Pi OS Trixie）重構與編寫規範

本文件是本專案中所有 AI 代理（含 Codex）改寫教材、維護範例程式與執行實機驗證的**唯一標準**。任何改動皆須嚴格遵守以下規範，違規項目視為驗收不通過。

## 1. 目標環境與單一真相來源（Single Source of Truth）

- **目標硬體與系統**：Raspberry Pi 5 + Raspberry Pi OS Trixie（Debian 13, `aarch64`, Python 3.13）+ Thonny IDE。
- **程式碼唯一來源**：所有實作範例程式與素材統一存放於課程 GitHub 儲存庫 `https://github.com/Samuel-ncu/BA5077-RP5-compatibility`。
- **禁止雙重維護**：教材文章內的程式碼區塊必須直接對應 GitHub 儲存庫內的檔案，不得在文章與 Repo 各自手寫或分叉。
- **教材與開發日誌分離**：所有「實測日期、舊版 Bookworm 差異備忘、未完成進度、環境除錯紀錄」一律寫在 `STATUS.md`，**嚴禁出現在面向學生的教材正文中**。

## 2. 標準 GitHub 儲存庫結構與下載連結規範

### 2.1 目錄結構

```text
<REPO_NAME>/
├── AGENTS.md                       # 本規範文件
├── STYLE_GUIDE.md                  # 老師個人講課語氣範本（Few-Shot Voice Anchor）
├── STATUS.md                       # 內部實測與上架狀態追蹤表（不對學生顯示）
├── requirements/
│   ├── requirements-cv.txt         # 鎖定版本：OpenCV contrib 與常用視覺套件
│   ├── requirements-yolo.txt       # 鎖定版本：PyTorch CPU、Ultralytics、Flask
│   └── requirements-edge.txt       # 鎖定版本：LiteRT、MediaPipe Tasks API
├── scripts/
│   ├── setup_cv.sh                 # 一鍵建立 ~/venvs/aiot-cv（含 --system-site-packages）
│   ├── setup_yolo.sh               # 一鍵建立 ~/venvs/aiot-yolo（含 --system-site-packages）
│   ├── setup_edge.sh               # 一鍵建立 ~/venvs/aiot-edge（含 --system-site-packages）
│   └── install_from_release.sh     # 教室網路異常時的 GitHub Releases 離線安裝備援腳本
├── assets/                         # 全課程共用測試圖、範例影片、模型設定檔
└── chapters/
    ├── ch11-opencv-env/
    ├── ch12-first-opencv/
    ├── ch13-camera-check/
    ├── ch14-picamera2-photo/
    └── ...（與課程編號 ch00~ch56 一對一對應）
```

### 2.2 第 00 章導讀必備項目

第 00 章導讀必須在一開頭就教會學生使用 GitHub，包含：
1. 首次同步全課程範例到本機：
   ```bash
   git clone https://github.com/Samuel-ncu/BA5077-RP5-compatibility.git ~/ba5077
   ```
2. 每次上課前更新範例：`cd ~/ba5077 && git pull`
3. 三個標準虛擬環境的對照表、一鍵安裝指令，以及**如何在 Thonny 右下角選擇 `~/venvs/<env>/bin/python`** 的明確步驟。
4. **離線／安裝失敗備援流程**：說明當教室網路不穩或 `pip` 安裝失敗時，如何從 GitHub Releases 下載預先打包的 `aarch64` Wheel 壓縮包並還原環境（見第 3.3 節）。

### 2.3 每章文章必備的「本課程式碼與素材」區塊

第 11 章以後的每一篇文章，開頭環境檢查後必須附上固定下載區塊，同時提供**本機路徑**與**直接下載連結**：

```markdown
> **本課檔案與環境**
> - **使用環境**：`~/venvs/aiot-cv`（請確認 Thonny 右下角直譯器已切換至此路徑）
> - **環境快速檢查**：`~/venvs/aiot-cv/bin/python -c "import cv2; from picamera2 import Picamera2; print('OK')"`
> - **本機位置**（已 `git clone`）：`~/ba5077/chapters/ch14-picamera2-photo/capture.py`
> - **GitHub 檢視**：`https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch14-picamera2-photo/capture.py`
> - **單檔下載**：`curl -LO https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch14-picamera2-photo/capture.py`
```

## 3. 虛擬環境標準（嚴禁每章自創環境）

### 3.1 全課程統一收斂為 3 個具名環境

所有虛擬環境一律使用**終端機標準指令**搭配 `--system-site-packages` 建立，確保每個環境都能直接使用系統透過 `apt` 安裝的 `Picamera2` 與 `libcamera`。

| 環境路徑 | 適用章節 | 核心套件 | 建置腳本 |
| :--- | :--- | :--- | :--- |
| `~/venvs/aiot-cv` | 第 11～38 章、第 54～56 章 | `opencv-contrib-python`、`numpy`、`pytesseract` + 系統 `Picamera2` | `scripts/setup_cv.sh` |
| `~/venvs/aiot-yolo` | 第 39～45 章 | `torch`（CPU）、`ultralytics`、`flask` + 系統 `Picamera2` | `scripts/setup_yolo.sh` |
| `~/venvs/aiot-edge` | 第 47～53 章 | `ai-edge-litert` / `mediapipe`（Tasks API）+ 系統 `Picamera2` | `scripts/setup_edge.sh` |

### 3.2 環境與程式碼硬性禁令

1. **禁止使用 Thonny GUI 建立虛擬環境或安裝套件**：避免 Python 3.13 出現 `No module named 'pkg_resources'` 錯誤及遺漏 `--system-site-packages`。Thonny 僅負責「選擇已建好的直譯器路徑」。
2. **禁止硬編碼使用者路徑**：全站程式碼與指令一律使用 `$HOME`、`~` 或 Python 的 `Path.home()` 表示家目錄，不得寫死 `/home/pi/`、`/home/student/` 等帳號路徑；正文出現 `/home/<帳號>/` 時，同一句必須是「例如帳號為…時」的示範句型。
3. **禁止環境名稱夾帶測試日期**：嚴禁出現如 `ba5077-yolov8-cpu-trixie-20261110` 等臨時命名。
4. **禁止將 `venv/` 資料夾直接推送至 GitHub**：Python venv 含絕對路徑與符號連結，跨帳號會失效且超過 GitHub 單檔 100 MB 上限；一律透過 `requirements/*.txt` + 腳本 + GitHub Releases 離線 Wheel 包發佈。
5. **禁止隱藏前置文章**：不得要求學生跳轉至不在 `00`～`56` 課表內的站外或未收錄文章才能完成實作。

### 3.3 標準建置腳本與 GitHub Releases 離線備援範本

#### `scripts/setup_cv.sh` 範本（`setup_yolo.sh` 與 `setup_edge.sh` 比照辦理）

```bash
#!/usr/bin/env bash
set -euo pipefail

ENV_DIR="$HOME/venvs/aiot-cv"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "建立虛擬環境：$ENV_DIR（啟用 --system-site-packages 以共用 Picamera2）"
mkdir -p "$HOME/venvs"
python3 -m venv --system-site-packages "$ENV_DIR"

"$ENV_DIR/bin/python" -m pip install --upgrade pip
"$ENV_DIR/bin/pip" install -r "$REPO_DIR/requirements/requirements-cv.txt"

echo "驗證套件..."
"$ENV_DIR/bin/python" -c "import cv2; from picamera2 import Picamera2; print('OpenCV:', cv2.__version__, '| Picamera2 OK')"
echo "完成！請在 Thonny 右下角選擇直譯器：$ENV_DIR/bin/python"
```

#### 離線備援包製作（老師／助教在 Trixie 上執行並上傳至 GitHub Releases）

```bash
mkdir -p wheels-cv
pip download -r requirements/requirements-cv.txt -d wheels-cv
tar -czf wheels-cv-trixie-arm64.tar.gz wheels-cv
```

#### `scripts/install_from_release.sh` 範本（學生安裝失敗時執行）

```bash
#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="${1:-aiot-cv}"      # aiot-cv | aiot-yolo | aiot-edge
REQ_KEY="${ENV_NAME#aiot-}"   # cv | yolo | edge
RELEASE_TAG="trixie-2026"
TARBALL="wheels-${REQ_KEY}-trixie-arm64.tar.gz"
URL="https://github.com/Samuel-ncu/BA5077-RP5-compatibility/releases/download/${RELEASE_TAG}/${TARBALL}"

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_DIR="$HOME/venvs/${ENV_NAME}"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "從 GitHub Releases 下載離線套件包：$TARBALL"
curl -fL "$URL" -o "$TMP_DIR/$TARBALL"
tar -xzf "$TMP_DIR/$TARBALL" -C "$TMP_DIR"

mkdir -p "$HOME/venvs"
python3 -m venv --system-site-packages "$ENV_DIR"
"$ENV_DIR/bin/pip" install --no-index --find-links="$TMP_DIR/wheels-${REQ_KEY}" \
  -r "$REPO_DIR/requirements/requirements-${REQ_KEY}.txt"

echo "離線還原完成！請在 Thonny 右下角選擇：$ENV_DIR/bin/python"
```

## 4. Clean-Room 連續性驗收規則（Definition of Done）

Codex 不得以「單篇另外開一個 venv 跑過」作為驗證通過依據。每篇教材上架前必須通過以下驗收：

1. **非 `pi` 帳號驗證**：在乾淨的 Raspberry Pi OS Trixie 環境使用非 `pi` 使用者（例如 `student`）執行測試。
2. **嚴格照表操課**：只執行第 00 章與目標章節（含其前置章節）頁面上的指令，不得私下補裝未寫入教材的套件。
3. **檔案同步檢查**：確認文章中的程式碼與 `chapters/chXX-.../` 下的檔案完全一致，且 GitHub blob / raw 下載連結皆回傳 HTTP 200。
4. **無舊殘留檢查**：搜尋全文確認無殘留舊課號（如 docstring 裡的「第 14 課」）、程式碼與指令無硬編碼家目錄、無日期後綴、無「未完成／尚未實測」字樣。
5. **更新 `STATUS.md`**：只有全部通過的章節才可標記為 `verified-trixie` 並公開；未通過者維持草稿狀態，不得混入學生課表。

## 5. 真人教學口氣與反 AI 味寫作規範

改寫時必須參考 `STYLE_GUIDE.md` 的老師講課語氣範本，並嚴格遵守以下結構與禁令。

### 5.1 教學脈絡：問題驅動（Problem-First）五段節奏

取消制式百科模板，每篇教材依真人上課節奏組織：
1. **這節課要做出什麼**：2～3 句直說今天的目標與畫面成果，直接切入主題。
2. **先跑出第一個結果**：提供最短路徑指令與對應 GitHub 檔案，讓學生 3 分鐘內先看到畫面動起來。
3. **拆解關鍵幾行程式**：不逐行翻譯程式碼，只挑學生最需要理解的 2～3 個核心參數或 API 講清楚「為什麼這樣寫」。
4. **教室現場常踩的坑**：只列 1～2 個在 Trixie 實機上真實發生過的錯誤訊息與排解方式。
5. **動手改改看**：給一個改 1～2 個參數就能觀察差異的小練習，銜接實作思考。

### 5.2 反 AI 味負面清單（Negative Constraints）

- **禁用制式八股標題**：禁止每篇重複出現「這篇會學到什麼」「需要的東西」「先懂幾個名詞」「小結」「下一篇預告」。
- **禁用後台稽核語氣**：嚴禁出現「原文還有、這次沒有實測」「依 56 篇分類屬於未完成」「舊版 Bookworm 曾使用…」「已於 2026-11-xx 實測」等內部編輯文字。
- **禁用 AI 翻譯腔與空泛總結**：禁止使用「值得注意的是」「總而言之」「透過本單元你已經掌握了」「接下來我們將深入探討」「毫無疑問」。
- **禁止說明書第三人稱**：改用台灣大學實作課老師對學生說話的自然口氣（例如「我們先跑一次看看」「這裡很容易漏掉負號」），不要寫「讀者可依下列步驟操作」。
- **禁止重複解釋基礎操作**：第 12 章之後不再重複解釋如何開終端機、如何在 Thonny 按 Run。
- **保留老師插話標記**：每篇在關鍵處預留 1～2 處註解 `<!-- INSTRUCTOR_NOTE: 建議補 1～2 句課堂經驗或專題應用提醒 -->`，方便老師最後花 2 分鐘注入個人教學現場感。

### 5.3 零基礎學生閱讀與操作審查規則（每章完稿必檢）

1. **指令單一化**：每個程式碼區塊只做一件事。安裝與驗證各用一個區塊；所有要學生執行的指令都獨立排成可複製區塊，表格只列對照資訊。
2. **主線防呆明確**：每一步只給當下要做的指令。未來章節、斷網備援或補充段落開頭標明「前面成功即可跳過」或「本次僅需執行第一項」，並指出何時需要回來。
3. **名詞對齊畫面**：寫出按鈕名稱、位置或可辨認的特徵，例如「按工具列的紅色停止鍵」。刪除非必要的 Linux 術語，其餘用當下的操作解釋。
4. **提供具體範例**：路徑預設寫 `~/` 或 `$HOME`；需要完整路徑時，一律以「例如帳號為 student 時…，請換成你自己 `echo $HOME` 顯示的路徑」的句型呈現。程式碼區塊內不得出現 `/home/<帳號>/`。
   單獨標明「以 pi 帳號為例」的純文字輸出可以顯示該帳號的完整路徑。
5. **必附驗證與排錯**：關鍵指令或程式之後，寫出學生能辨認的成功畫面或字樣，再提供一項最常見錯誤及其排除方式。

## 6. 既有課程優先修復順序

1. **Phase 1（基礎建設）**：建立 GitHub Repo 骨架、`requirements/*.txt`、`scripts/setup_*.sh`、補齊 `STYLE_GUIDE.md`，並重寫第 00 章導讀（加入 GitHub 與離線備援教學）。
2. **Phase 2（打通第 11～15 章地基）**：重寫第 11 章改用終端機建 `~/venvs/aiot-cv`、補齊第 12～13 章實機步驟與缺失程式碼、在 Trixie 重跑第 14～15 章並移除隱藏文章依賴。
3. **Phase 3（清理 OpenCV 單元，第 16～38 章）**：全部對齊 `~/venvs/aiot-cv` 與 GitHub 檔案，在 Trixie 重跑仍停留在 Bookworm 的章節（如第 25 章）。
4. **Phase 4（清理 AI 框架單元，第 39～56 章）**：統一收斂至 `~/venvs/aiot-yolo` 與 `~/venvs/aiot-edge`，清除 `/home/pi/` 與日期後綴，並將 MediaPipe 全面對齊新版 Tasks API。
