# 56｜看得到也讀得出：EAST 加 Tesseract

物件框表示畫面裡有東西，文字框也只告訴我們字的位置。最後一章把框裁成小圖，交給 Tesseract 讀出來，再用同一條流程做一個能展示的 Pi 文字讀取器。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

點 Thonny 右下角，從 aiot-edge 切回 `aiot-cv`。選自己的直譯器，再按工具列的紅色停止鍵，讓下方 Shell 使用選好的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

- `~/ba5077/chapters/ch56-east-ocr/read_text_image.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch56-east-ocr/read_text_image.py)）。
- `~/ba5077/chapters/ch56-east-ocr/read_text_camera.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch56-east-ocr/read_text_camera.py)）。
- 三章共用的 EAST 函式檔在 `~/ba5077/教材/範例程式/east_helpers.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/%E6%95%99%E6%9D%90/%E7%AF%84%E4%BE%8B%E7%A8%8B%E5%BC%8F/east_helpers.py)）。把整份教材保留在 `~/ba5077/`，程式會從這個位置找到函式。

## 先確認 OpenCV 和 OCR 都準備好了

點 Thonny 右下角，選自己的直譯器，按工具列的紅色停止鍵，再確認右下角為 `aiot-cv`。本章主線用英文辨識資料。先在 Pi 終端機列出已安裝的語言。

```bash
tesseract --list-langs
```

看到 `eng` 就往下。若顯示 `command not found` 或沒有 `eng`，才進入下一節。

### 英文資料找不到時

前面成功即可跳過。先更新套件清單。

```bash
sudo apt update
```

跑完沒有下載錯誤，再安裝 Tesseract 和英文資料。如果網路錯誤，先確認 Pi 已連上教室網路。

```bash
sudo apt install -y tesseract-ocr tesseract-ocr-eng
```

安裝完成後，回上一步列一次語言，應看到 `eng`。若提示權限不足，請由管理這台 Pi 的人執行。Tesseract 列出語言時會同時顯示資料資料夾。標準 Trixie 位置是 `/usr/share/tesseract-ocr/5/tessdata/eng.traineddata`。

## 先讓程式讀出教材文字

沿用第 54 章已驗證的 `~/ba5077/models/frozen_east_text_detection.pb`。用「檔案管理員」打開 `~/ba5077/教材/圖檔/text-board.png` 確認英文字能看清楚。到 Thonny 執行 `read_text_image.py`。

```python
from pathlib import Path
import subprocess
import sys

import cv2
import numpy as np

repo = Path.home() / 'ba5077'
# 沿用教材的 EAST 解碼函式。
sys.path.insert(0, str(repo / '教材' / '範例程式'))
from east_helpers import detect_text

model = repo / 'models' / 'frozen_east_text_detection.pb'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing EAST model: {model}')
net = cv2.dnn.readNet(str(model))


def read_region(image):
    ok, png = cv2.imencode('.png', image)
    if not ok:
        raise ValueError('Cannot encode crop')
    result = subprocess.run(
        ['tesseract', 'stdin', 'stdout', '-l', 'eng', '--psm', '7'],
        input=png.tobytes(), capture_output=True,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode('utf-8', errors='replace').strip())
    return ' '.join(result.stdout.decode('utf-8').split())


image_path = repo / '教材' / '圖檔' / 'text-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')

boxes = sorted(detect_text(net, image), key=lambda box: (box[1], box[0]))
height, width = image.shape[:2]
annotated = image.copy()
print('EAST boxes:', len(boxes), flush=True)
for number, (left, top, right, bottom) in enumerate(boxes, 1):
    crop = image[max(0, top - 5):min(height, bottom + 5),
                 max(0, left - 5):min(width, right + 5)]
    text = read_region(crop)
    print(f"{number}: ({left}, {top}, {right}, {bottom}) {text!r}", flush=True)
    cv2.rectangle(annotated, (left, top), (right, bottom), (0, 180, 0), 2)
    cv2.putText(annotated, str(number), (left, max(20, top - 5)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

output = repo / 'chapters' / 'ch56-east-ocr' / 'ch56-ocr-boxes.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), annotated):
    raise OSError(f'Cannot save image: {output}')
print('saved:', output.name)
```

Shell 會列 `EAST boxes:` 和框數，接著每行依序列出框編號、座標、辨識文字，例如 `5: (326, 307, 573, 367) 'HELLO'`。框的位置或順序可能隨版本與照片變動。看到 `saved: ch56-ocr-boxes.png` 後，用「檔案管理員」雙擊 `~/ba5077/chapters/ch56-east-ocr/ch56-ocr-boxes.png`，利用圖上的編號找到 Shell 的同一行。程式只存圖，沒有預覽。重跑會更新同名 PNG。

若 Shell 提示 `Error opening data file`，回前面列語言確認 `eng`。若出現 `Missing EAST model:`，回第 54 章。若記錄有框但部分字缺失，先看輸出圖是否已切掉字的兩端。

`detect_text()` 找區域，`read_region()` 讀區域。程式在框外多留 5 像素，以免裁掉筆畫。`--psm 7` 讓 Tesseract 把每塊裁圖視為單行，同一行若被截成數個框，文字也可能被拆開。

## 有相機再試即時讀取

前面成功即可跳過。想把讀取器接上相機時，在鏡頭看得到的另一個螢幕顯示上面的文字板，或用印好的英文板。關掉第 55 章的預覽，在 Thonny 開啟 `read_text_camera.py` 按 Run。

```python
from pathlib import Path
import subprocess
import sys
import time

import cv2
from picamera2 import Picamera2

repo = Path.home() / 'ba5077'
# 沿用教材的 EAST 解碼函式。
sys.path.insert(0, str(repo / '教材' / '範例程式'))
from east_helpers import detect_text

model = repo / 'models' / 'frozen_east_text_detection.pb'
if not model.is_file() or not model.stat().st_size:
    raise FileNotFoundError(f'Missing EAST model: {model}')
net = cv2.dnn.readNet(str(model))


def read_region(image):
    ok, png = cv2.imencode('.png', image)
    if not ok:
        raise ValueError('Cannot encode crop')
    result = subprocess.run(
        ['tesseract', 'stdin', 'stdout', '-l', 'eng', '--psm', '7'],
        input=png.tobytes(), capture_output=True,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode('utf-8', errors='replace').strip())
    return ' '.join(result.stdout.decode('utf-8').split())


camera = Picamera2()
frames = 0
try:
    camera.configure(camera.create_preview_configuration(
        main={'size': (640, 480), 'format': 'RGB888'}))
    camera.start()
    time.sleep(1)
    start = time.monotonic()
    while time.monotonic() - start < 25:
        frame = camera.capture_array()
        boxes = sorted(detect_text(net, frame), key=lambda box: (box[1], box[0]))
        height, width = frame.shape[:2]
        texts = []
        shown = frame.copy()
        for left, top, right, bottom in boxes:
            crop = frame[max(0, top - 5):min(height, bottom + 5),
                         max(0, left - 5):min(width, right + 5)]
            texts.append(read_region(crop))
            cv2.rectangle(shown, (left, top), (right, bottom), (0, 180, 0), 2)
        frames += 1
        print(f'frame {frames}: {len(boxes)} boxes; {texts}', flush=True)
        cv2.imshow('EAST and Tesseract - Q to stop', shown)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    camera.close()
    cv2.destroyAllWindows()
    print('frames:', frames)
    print('camera released')
```

預覽視窗叫 `EAST and Tesseract - Q to stop`，用框顯示文字的位置。Shell 每張一行，例如 `frame 1: 0 boxes; []` 表示第一張沒有框，實際有字時列表會填入文字。點視窗按 q 可提早結束，程式也會在約 25 秒後自動結束，最後印出 `frames:` 和 `camera released`。沒有存圖或影片。若有畫面但讀不到字，把文字板移近並避開反光。若 `No module named 'picamera2'`，確認右下角並回第 00 章檢查相機套件。

## 需要繁體中文字時

前面成功即可跳過。只在要讀繁體中文時安裝資料包。

```bash
sudo apt install -y tesseract-ocr-chi-tra
```

完成後用前面的語言清單確認 `chi_tra`。標準 Trixie 的語言檔在 `/usr/share/tesseract-ocr/5/tessdata/chi_tra.traineddata`，由 [Debian 語言資料套件](https://packages.debian.org/trixie/all/tesseract-ocr-chi-tra/filelist) 管理。若清單裡還是沒有 `chi_tra`，請核對安裝訊息並確認網路後重試。先用「檔案管理員」雙擊 `~/ba5077/教材/圖檔/supplement11-chinese-input.png`，確認教材上的中文字是完整可讀的。

用終端機辨識整張中文教材圖。

```bash
tesseract "$HOME/ba5077/教材/圖檔/supplement11-chinese-input.png" stdout -l chi_tra --psm 6
```

結果直接印在終端機。檢查是否讀出圖中的「樹莓派影像處理」等字句，空格和辨識結果可能依版本而變。若出現 `cannot read input file`，先確認上方圖片路徑能開啟。這個步驟只在終端機顯示文字，沒有預覽或輸出檔。

<!-- INSTRUCTOR_NOTE: 可補學生展示時怎麼解釋有框卻讀錯字 -->

## 把最後一章做成一分鐘展示

先用英文教材圖做主線。保留一張原圖、對應的編號結果圖，以及 Shell 裡一行你核對過的文字。展示時指出哪一步找框、哪一步讀字，再說一個你觀察到的漏框或錯字，以及你會改哪個條件。如果當天相機可用，可以加上即時畫面，並示範按 q 釋放相機。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，只執行對應檔名的下載指令。完成後用「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

下載 `read_text_image.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch56-east-ocr/read_text_image.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch56-east-ocr/read_text_image.py"
```

下載 `read_text_camera.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch56-east-ocr/read_text_camera.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch56-east-ocr/read_text_camera.py"
```
