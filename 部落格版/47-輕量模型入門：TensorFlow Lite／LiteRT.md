# 47｜輕量模型入門：TensorFlow Lite／LiteRT

手上已經有一張物件圖，只想知道整張圖比較像什麼。這次用 LiteRT 讀取 MobileNetV1，請模型排出它最有把握的三個類別。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用 `~/venvs/aiot-edge`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-edge/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

`~/ba5077/chapters/ch47-litert-image/classify_image.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch47-litert-image/classify_image.py)）。

### 先把 aiot-edge 裝好

在 Pi 的終端機執行。

```bash
bash ~/ba5077/scripts/setup_edge.sh
```

完成時會印出直譯器路徑，結尾是 `aiot-edge/bin/python`。若出現 `No module named 'picamera2'`，先依第 00 章安裝 Pi 的相機套件，再跑一次。

另外執行套件匯入檢查。

```bash
~/venvs/aiot-edge/bin/python -c "from ai_edge_litert.interpreter import Interpreter; from mediapipe.tasks.python import vision; print('LiteRT and MediaPipe OK')"
```

看到 `LiteRT and MediaPipe OK` 即可繼續。若出現 `No module named 'ai_edge_litert'` 或 `No module named 'mediapipe'`，確認檢查指令用的是 `~/venvs/aiot-edge/bin/python`，再回到安裝步驟。

點 Thonny 右下角的直譯器，選自己的直譯器，再按工具列的紅色停止鍵。確認右下角為 `aiot-edge`。

## 取出 MobileNetV1，準備類別名稱

若已準備好模型和標籤，可直接做對應的非空驗證。以下把共用檔案放在 `~/ba5077/models/`。

下載上游的 MobileNetV1 壓縮檔。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/mobilenet.tgz" https://storage.googleapis.com/download.tensorflow.org/models/mobilenet_v1_2018_08_02/mobilenet_v1_1.0_224_quant.tgz
```

進度到 100% 後，從壓縮檔取出本課用的模型。

```bash
tar -xOzf "$HOME/ba5077/models/mobilenet.tgz" ./mobilenet_v1_1.0_224_quant.tflite > "$HOME/ba5077/models/mobilenet.tflite"
```

確認模型檔案非空。

```bash
test -s "$HOME/ba5077/models/mobilenet.tflite" && echo "mobilenet.tflite OK"
```

若看不到 `mobilenet.tflite OK`，先重做下載，再取出模型。若 `tar` 顯示找不到壓縮檔，用「檔案管理員」確認 `~/ba5077/models/mobilenet.tgz` 存在。

下載標籤檔。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/mobilenet-labels.txt" https://raw.githubusercontent.com/tensorflow/tensorflow/master/tensorflow/lite/java/demo/app/src/main/assets/labels_mobilenet_quant_v1_224.txt
```

確認標籤檔案非空。

```bash
test -s "$HOME/ba5077/models/mobilenet-labels.txt" && echo "mobilenet-labels.txt OK"
```

看到 `mobilenet-labels.txt OK` 即可繼續。若沒有這行，確認網路可用再下載一次。第 48 章沿用這兩個已檢查的檔案。

## 讓模型看一張教材圖

用「檔案管理員」開啟 `~/ba5077/教材/圖檔/lesson24-camera-roi.png`。這張圖裁自相機拍攝的螢幕畫面，畫面裡是 AI 生成的物件圖。在 Thonny 開啟 `classify_image.py` 按 Run。

```python
from pathlib import Path
from importlib.metadata import version
import sys
import cv2
import numpy as np
from ai_edge_litert.interpreter import Interpreter

repo = Path.home() / 'ba5077'
models = repo / 'models'
model_path = models / 'mobilenet.tflite'
labels_path = models / 'mobilenet-labels.txt'
for path in (model_path, labels_path):
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(f'Missing model or labels: {path}')
print("Python:", sys.version.split()[0])
print("LiteRT:", version("ai-edge-litert"))
print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)
image_path = repo / '教材' / '圖檔' / 'lesson24-camera-roi.png'
data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
if image is None:
    raise ValueError(f'Cannot read image: {image_path}')
labels = labels_path.read_text(encoding='utf-8').splitlines()
interpreter = Interpreter(model_path=str(model_path))
interpreter.allocate_tensors()
input_info = interpreter.get_input_details()[0]
output_info = interpreter.get_output_details()[0]
print('input shape:', tuple(map(int, input_info['shape'])))
print('input dtype:', input_info['dtype'].__name__)
print('input quantization:', input_info['quantization'])
print('output quantization:', output_info['quantization'])
if tuple(input_info['shape']) != (1, 224, 224, 3) or input_info['dtype'] != np.uint8:
    raise RuntimeError('此程式預期 MobileNetV1 量化模型的 uint8 224x224 RGB 輸入')
rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
rgb = cv2.resize(rgb, (224, 224))
interpreter.set_tensor(input_info['index'], np.expand_dims(rgb, axis=0))
interpreter.invoke()
raw = interpreter.get_tensor(output_info['index'])[0]
scale, zero = output_info['quantization']
scores = (raw.astype(np.float32) - zero) * scale
if len(labels) != len(scores):
    raise RuntimeError('標籤數與模型輸出數不一致')
for index in np.argsort(scores)[-3:][::-1]:
    print(f'top class: {index} {labels[index]} {scores[index]:.4f}')
```

Shell 應有 `input shape: (1, 224, 224, 3)`、`input dtype: uint8` 和三行以 `top class:` 開頭的分類結果。類別和分數可隨素材變動。本程式只輸出 Shell 文字，沒有預覽視窗或輸出圖檔。若出現 `Missing model or labels:`，回到模型和標籤的非空驗證。若出現 `FileNotFoundError` 或 `Cannot read image:` 且指出教材圖，先用「檔案管理員」確認路徑與圖片是否能開啟。

`resize` 把圖變成模型需要的 224 × 224。`uint8` 代表每個輸入值可用 0～255 的整數表示。模型輸出也是壓縮成整數的數字，程式用模型提供的比例與偏移轉回分數，再把類別名稱排出來。

<!-- INSTRUCTOR_NOTE: 可補一個整張圖分類和逐個物件畫框的實例 -->

## 猜猜裁切會影響什麼

前面成功即可跳過。想多練習時，把輸入圖改成 `~/ba5077/教材/圖檔/objects-board.png`，比較三行 `top class:` 和裁切圖的結果。先猜某個物件占畫面的比例變大後，排名會怎麼變。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，用以下指令單獨補檔。下載後到「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch47-litert-image/classify_image.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch47-litert-image/classify_image.py"
```
