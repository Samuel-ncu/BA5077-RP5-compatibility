# 54｜找出圖中的文字框：EAST

上一章用點找手指，現在換一個任務：一張圖裡的字在哪裡？先讓 EAST 把位置框出來，等第 56 章再念出框裡的字。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

點 Thonny 右下角，從 aiot-edge 切回 `aiot-cv`。選自己的直譯器，再按工具列的紅色停止鍵，讓下方 Shell 使用選好的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

- `~/ba5077/chapters/ch54-east-image/detect_text_image.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch54-east-image/detect_text_image.py)）。
- 三章共用的 EAST 函式檔在 `~/ba5077/教材/範例程式/east_helpers.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/%E6%95%99%E6%9D%90/%E7%AF%84%E4%BE%8B%E7%A8%8B%E5%BC%8F/east_helpers.py)）。把整份教材保留在 `~/ba5077/`，程式會從這個位置找到函式。

## 先切回 OpenCV 的環境

在 Thonny 右下角選自己的直譯器，按工具列的紅色停止鍵。確認右下角為 `aiot-cv` 後，在 Pi 終端機檢查 OpenCV。

```bash
~/venvs/aiot-cv/bin/python -c "import cv2; print('OpenCV OK')"
```

看到 `OpenCV OK` 就往下。若出現 `No module named 'cv2'` 或路徑不存在，回 [第 11 章](./11-%E5%9C%A8%20Thonny%20%E6%BA%96%E5%82%99%20OpenCV%20%E5%B7%A5%E5%85%B7%E7%AE%B1%EF%BC%9A%E8%99%9B%E6%93%AC%E7%92%B0%E5%A2%83%E8%88%87%E5%AE%89%E8%A3%9D.md) 的 `aiot-cv` 安裝步驟，再檢查一次。

## 下載 EAST，先檢查檔案

若已下載同一份模型，可直接做非空檢查。第一次請下載到 `~/ba5077/models/frozen_east_text_detection.pb`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/frozen_east_text_detection.pb" https://raw.githubusercontent.com/oyyd/frozen_east_text_detection.pb/master/frozen_east_text_detection.pb
```

下載完成後，單獨檢查檔案。

```bash
test -s "$HOME/ba5077/models/frozen_east_text_detection.pb" && echo "EAST model OK"
```

看到 `EAST model OK` 才開程式。若沒有這行或下載中斷，先確認網路，再重跑下載指令。

## 在教材文字板上找框

用「檔案管理員」雙擊 `~/ba5077/教材/圖檔/text-board.png`。圖是相機拍下另一個螢幕上的英文練習文字，再裁切校正。確認文字清楚後，在 Thonny 執行 `detect_text_image.py`。

```python
from pathlib import Path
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

image_path = repo / '教材' / '圖檔' / 'text-board.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')

boxes = detect_text(net, image)
for left, top, right, bottom in boxes:
    cv2.rectangle(image, (left, top), (right, bottom), (0, 180, 0), 2)

output = repo / 'chapters' / 'ch54-east-image' / 'ch54-text-boxes.png'
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), image):
    raise OSError(f'Cannot save image: {output}')
print('EAST boxes:', len(boxes))
print('saved:', output.name)
```

原教材圖的 Shell 範例為 `EAST boxes: 10`，換圖時框數會變，看到 `saved: ch54-text-boxes.png` 後用「檔案管理員」雙擊 `~/ba5077/chapters/ch54-east-image/ch54-text-boxes.png`。成功時英文字附近會有綠框。本例只存圖，沒有預覽視窗。若 `No module named 'east_helpers'`，確認上方共用檔路徑存在，並在原位置打開整份教材。若有 `Missing EAST model:`，回模型檢查。

`detect_text()` 先找出像文字的區塊，再把很靠近且重疊的候選框去掉。模型內部用 320 × 320 運算，畫框時把位置換回原圖大小。框可能包住一個詞，也可能只包到半行。

<!-- INSTRUCTOR_NOTE: 可補課堂上用綠框判斷是否漏抓字的例子 -->

## 看漏框的位置

前面成功即可跳過。想多練習時，先圈出沒有被框到的字，再把程式呼叫改成 `detect_text(net, image, threshold=0.6)`。比較 Shell 的框數和結果圖，看看哪些框先消失。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，只執行對應檔名的下載指令。完成後用「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

下載 `detect_text_image.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch54-east-image/detect_text_image.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch54-east-image/detect_text_image.py"
```

若缺少共用的 `east_helpers.py`，只下載這一份。確認「檔案管理員」裡的 `~/ba5077/教材/範例程式/east_helpers.py` 存在，再回 Thonny 執行。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/教材/範例程式/east_helpers.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E7%AF%84%E4%BE%8B%E7%A8%8B%E5%BC%8F/east_helpers.py"
```
