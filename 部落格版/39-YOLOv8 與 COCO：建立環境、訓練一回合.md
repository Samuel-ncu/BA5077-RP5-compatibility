# 39｜YOLOv8 與 COCO：建立環境、訓練一回合

拿到一個會辨識物件的模型後，怎麼知道自己練過的版本真的存下來了？今天在 Pi 上用 COCO8 練一回合，再用存下的權重辨識一張驗證圖。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

使用環境為 `~/venvs/aiot-yolo`。Thonny 請選自己的直譯器。例如帳號為 student 時是 `/home/student/venvs/aiot-yolo/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。

- `~/ba5077/chapters/ch39-yolo-training/train_coco8.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch39-yolo-training/train_coco8.py)）
- `~/ba5077/chapters/ch39-yolo-training/check_training.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch39-yolo-training/check_training.py)）

### 先把 aiot-yolo 裝好

在終端機執行安裝指令。

```bash
bash ~/ba5077/scripts/setup_yolo.sh
```

安裝完成時，最後一行是直譯器完整路徑，結尾是 `aiot-yolo/bin/python`。若出現 `No module named 'picamera2'`，先完成第 00 章的 Raspberry Pi 系統工具與相機套件準備，再重跑安裝指令。

在終端機單獨檢查 YOLO 套件。

```bash
~/venvs/aiot-yolo/bin/python -c "import ultralytics; print('Ultralytics OK')"
```

看到 `Ultralytics OK` 就能往下做。若出現 `No module named 'ultralytics'`，先確認檢查指令開頭是 `~/venvs/aiot-yolo/bin/python`，再回到上一步把安裝跑完。

點 Thonny 右下角的直譯器，選自己的直譯器。按工具列的紅色停止鍵，讓下方 Shell 用新直譯器重新啟動。確認右下角為 `aiot-yolo`。

### 下載權重，先確認檔案有內容

若已用本節方式下載過，可跳到非空驗證。這份預先訓練好的權重也會用在第 40～45 章。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/models/yolov8n.pt" https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n.pt
```

看到下載達到 100%，再在終端機執行檔案檢查。

```bash
test -s "$HOME/ba5077/models/yolov8n.pt" && echo "yolov8n.pt OK"
```

看到 `yolov8n.pt OK` 即可繼續。若沒有這行或下載報錯，先確認 Pi 能連網，再重做下載。

## 訓練一回合，找到自己的權重

在 Thonny 開啟 `train_coco8.py` 按 Run。第一次需要連網下載 COCO8 和一個字型檔 Arial.ttf，讓進度跑完。[COCO8](https://docs.ultralytics.com/datasets/detect/coco8/) 是含 4 張訓練圖和 4 張驗證圖的練習資料集。圖上的物件位置與類別標記是模型練習時的答案。

```python
from pathlib import Path
import os

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
folder = repo / 'chapters' / 'ch39-yolo-training'
folder.mkdir(parents=True, exist_ok=True)
config = folder / 'ultralytics-config'
config.mkdir(exist_ok=True)
os.environ['YOLO_CONFIG_DIR'] = str(config)
os.chdir(folder)

from ultralytics import YOLO, settings
from ultralytics.utils import DATASETS_DIR
import torch
import ultralytics

settings.update({'datasets_dir': str(folder / 'datasets'), 'sync': False})
print('datasets folder:', DATASETS_DIR, flush=True)
if DATASETS_DIR.resolve() != (folder / 'datasets').resolve():
    raise RuntimeError(f'Datasets folder should be {folder / "datasets"}')
print('Ultralytics:', ultralytics.__version__, flush=True)
print('PyTorch:', torch.__version__, 'CUDA available:', torch.cuda.is_available(), flush=True)
model = YOLO(str(weights))
print('class count:', len(model.names), 'class 0:', model.names[0], flush=True)
model.train(data='coco8.yaml', epochs=1, imgsz=320, batch=1,
                      workers=0, device='cpu', amp=False, plots=False,
                      project=str(folder / 'runs'), name='coco8-one-epoch', exist_ok=True)
save_dir = Path(model.trainer.save_dir)
print('training directory:', save_dir, flush=True)
print('best weights exist:', (save_dir / 'weights' / 'best.pt').is_file(), flush=True)
print('last weights exist:', (save_dir / 'weights' / 'last.pt').is_file(), flush=True)
```

Shell 第一行是 `datasets folder:`，結尾要是 `ch39-yolo-training/datasets`。Ultralytics 在 `import` 那一刻就決定資料集要下載到哪裡，第一次執行時會用當下的工作資料夾，所以程式先用 `os.chdir(folder)` 切到本課資料夾，再 `import`。少了這一行，COCO8 會跑到 Thonny 上次停留的資料夾，下一步就找不到驗證圖。

看到 `best weights exist: True` 和 `last weights exist: True`，就到「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch39-yolo-training/runs/coco8-one-epoch/weights/`（開頭的 `~` 換成自己的家目錄），核對 `best.pt`、`last.pt`。重跑會更新這個資料夾內的成果。若資料集下載失敗，先確認網路可用，再重新執行 `train_coco8.py`。

## 打開 best.pt，讓它自己看一張圖

在 Thonny 執行 `check_training.py`。

```python
from pathlib import Path
import os

folder = Path.home() / 'ba5077/chapters/ch39-yolo-training'
os.environ['YOLO_CONFIG_DIR'] = str(folder / 'ultralytics-config')

from ultralytics import YOLO

weights = folder / 'runs/coco8-one-epoch/weights/best.pt'
image = folder / 'datasets/coco8/images/val/000000000036.jpg'
for path in (weights, image):
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(path)
model = YOLO(str(weights))
results = model.predict(source=str(image), imgsz=320, device='cpu', verbose=False, save=False)
print('weights loaded:', weights.is_file())
print('images processed:', len(results))
print('image shape:', results[0].orig_shape)
print('detections:', len(results[0].boxes))
print('classes:', [results[0].names[int(c)] for c in results[0].boxes.cls])
```

Shell 要出現 `weights loaded: True` 和 `images processed: 1`。驗證圖在 `~/ba5077/chapters/ch39-yolo-training/datasets/coco8/images/val/000000000036.jpg`，可用「檔案管理員」開圖。這張圖來自第一次執行 `train_coco8.py` 時由 Ultralytics 自動下載的 COCO8 資料集，請先連上網路並把訓練跑完。若找不到驗證圖，確認訓練已成功結束，並檢查 `~/ba5077/chapters/ch39-yolo-training/datasets/coco8/` 是否存在。本步驟在 Shell 顯示結果，沒有另外開預覽視窗或輸出圖片。若出現 `FileNotFoundError`，看 Shell 最後一行缺的是權重還是驗證圖，再回上一節完成訓練或資料下載。

`epochs=1` 表示把訓練小圖看過一輪，`device='cpu'` 指定用 Pi 的 CPU。`best.pt` 保存驗證表現最佳的一回合，`last.pt` 保存最後一回合。這裡只有一回合，圖又少，能載入並辨識一張圖，只能說明訓練和讀取流程有接通。

<!-- INSTRUCTOR_NOTE: 可補充學生第一次看到訓練進度時該看哪一行 -->

## 兩個檔案各負責什麼？

前面成功即可跳過。想多練習時，看看 `best.pt` 和 `last.pt` 的檔案大小，比一比它們的用途。再說一種需要更多驗證照片的情境。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材、且確認缺少以下哪個檔案時，只執行該檔案對應的下載指令。下載後到「檔案管理員」確認檔案存在，再回到前面的執行步驟。若出現 `404`，請核對分支與檔名。

下載 `train_coco8.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch39-yolo-training/train_coco8.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch39-yolo-training/train_coco8.py"
```

下載 `check_training.py`。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch39-yolo-training/check_training.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch39-yolo-training/check_training.py"
```
