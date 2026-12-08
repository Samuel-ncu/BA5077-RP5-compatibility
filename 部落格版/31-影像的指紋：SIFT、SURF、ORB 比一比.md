# 31｜影像的指紋：SIFT、SURF、ORB 比一比

先在兩張校正圖找出能當記號的點。用同一批圖比對 SIFT 和 ORB 各挑了哪些位置。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch31-features/compare_features.py`
- [GitHub 檢視 compare_features.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch31-features/compare_features.py)

在 Pi 的「檔案管理員」把兩張圖複製到程式旁。下面是 student 帳號的完整位置。其他帳號請用自己的家目錄。若只有單檔，可從連結下載原圖，保留檔名。

- [feature-board-a.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/feature-board-a.png)：從 `~/ba5077/教材/圖檔/feature-board-a.png` 複製到 `~/ba5077/chapters/ch31-features/feature-board-a.png`。
- [feature-board-b.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/feature-board-b.png)：從 `~/ba5077/教材/圖檔/feature-board-b.png` 複製到 `~/ba5077/chapters/ch31-features/feature-board-b.png`。

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若沒有，依第 00 章選自己的執行檔，然後按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開上方範例，再按綠色 Run（執行）鍵。找不到 .py 時，先確認 ba5077 下載位置。

Shell 會印 SIFT keypoints: 和 ORB keypoints:，每行的兩個數分別屬於圖 A 和圖 B。例如本課圖可見 SIFT keypoints: 1320 1192 與 ORB keypoints: 1200 1200。套件版本不同時，數目可能略變。看到 saved: ch31-sift-points.png 和 saved: ch31-orb-points.png 後，用 Pi 的「檔案管理員」按 Ctrl+L，分別開啟：

- `~/ba5077/chapters/ch31-features/ch31-sift-points.png`
- `~/ba5077/chapters/ch31-features/ch31-orb-points.png`

兩張結果都應看見左右原圖和綠色特徵點。本程式只存檔，沒有預覽視窗。若顯示 `Put feature-board-a.png and feature-board-b.png in` 加上本課資料夾路徑，核對圖片是否和 .py 放在一起以及檔名是否正確。

```python
from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch31-features'
image_a = cv2.imread(str(folder / "feature-board-a.png"))
image_b = cv2.imread(str(folder / "feature-board-b.png"))
if image_a is None or image_b is None:
    raise FileNotFoundError(f"Put feature-board-a.png and feature-board-b.png in {folder}")
gray_a = cv2.cvtColor(image_a, cv2.COLOR_BGR2GRAY)
gray_b = cv2.cvtColor(image_b, cv2.COLOR_BGR2GRAY)

detectors = [("SIFT", cv2.SIFT_create()), ("ORB", cv2.ORB_create(nfeatures=1200))]
try:
    detectors.insert(1, ("SURF", cv2.xfeatures2d.SURF_create()))
except (AttributeError, cv2.error):
    print("SURF unavailable in this OpenCV build")

for name, detector in detectors:
    keys_a = detector.detect(gray_a, None)
    keys_b = detector.detect(gray_b, None)
    marked_a = cv2.drawKeypoints(image_a, keys_a, None, color=(0, 255, 0))
    marked_b = cv2.drawKeypoints(image_b, keys_b, None, color=(0, 255, 0))
    output = folder / f"ch31-{name.lower()}-points.png"
    if not cv2.imwrite(str(output), cv2.hconcat([marked_a, marked_b])):
        raise OSError(f"Cannot save {output.name}")
    print(name, "keypoints:", len(keys_a), len(keys_b))
    print("saved:", output.name)
```

特徵點是程式挑出來的影像位置，例如轉角或紋理變化大的地方。比較綠點落在哪些位置。單靠點數，還不能判定哪組更適合下一章的配對。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 表示這個環境能載入 OpenCV。 回 Thonny 對照同一個執行檔，按紅色停止鍵後再試。若終端機也找不到 cv2 或 Python，回第 11 章補做建置。

## 想了解 SURF 為什麼沒有圖

**前面成功即可跳過。** 如果 Shell 印 SURF unavailable in this OpenCV build，表示手上這份 OpenCV 不提供可用的 SURF。SIFT 和 ORB 應繼續輸出，這一章就可以比較這兩組。若環境支援 SURF，才會額外印 SURF keypoints: 與 saved: ch31-surf-points.png。此時從 `~/ba5077/chapters/ch31-features/ch31-surf-points.png` 開圖。這一課不需要另建環境。

## 想只下載本章的程式

**前面成功即可跳過。** 若手邊已有輸入圖片、只缺程式，在 Pi「終端機」貼下方指令區塊：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch31-features/compare_features.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch31-features/compare_features.py"
```

在檔案管理員確認檔案已出現在 `~/ba5077/chapters/ch31-features/compare_features.py`。把本課的輸入圖片放在同一個資料夾。若顯示 404，核對本課 GitHub 檢視連結與檔名。下載到同一位置會更新原有檔案，請先保留改過的練習。

**換你試試。** 在練習副本把 ORB 的 nfeatures 從 1200 改為 600，重跑後比較 ORB keypoints: 的數字。先保留前一輪 PNG，重跑會更新同名圖。
