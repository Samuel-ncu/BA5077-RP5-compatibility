# 33｜用 ORB 找特徵點並配對

讓 ORB 挑出影像中的局部記號，再把兩張圖上的候選配對畫成線。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 完整路徑範例：`~/ba5077/chapters/ch33-orb/match_orb.py`
- [GitHub 檢視 match_orb.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch33-orb/match_orb.py)

在 Pi 的「檔案管理員」把兩張圖複製到程式旁。下面是 student 帳號的完整位置。其他帳號請用自己的家目錄。若只有單檔，可從連結下載原圖，保留檔名。

- [feature-board-a.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/feature-board-a.png)：從 `~/ba5077/教材/圖檔/feature-board-a.png` 複製到 `~/ba5077/chapters/ch33-orb/feature-board-a.png`。
- [feature-board-b.png](https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/%E6%95%99%E6%9D%90/%E5%9C%96%E6%AA%94/feature-board-b.png)：從 `~/ba5077/教材/圖檔/feature-board-b.png` 複製到 `~/ba5077/chapters/ch33-orb/feature-board-b.png`。

## 在 Thonny 執行

在 Pi 桌面的 Thonny 確認右下角已切到 aiot-cv。若沒有，依第 00 章選自己的執行檔，然後按工具列紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」開上方範例，再按綠色 Run（執行）鍵。找不到 .py 時，先確認 ba5077 下載位置。

Shell 應印 ORB keypoints:、ORB cross-check matches:，最後是 saved: ch33-orb-matches.png。兩張圖應有特徵點，候選數應大於 0。原圖的一次輸出是 ORB cross-check matches: 434。這段只存圖，用 Pi 的「檔案管理員」按 Ctrl+L，貼上 `~/ba5077/chapters/ch33-orb/ch33-orb-matches.png`（開頭的 `~` 換成自己的家目錄）。先找出連到相同圖案的線。

若顯示 `Put feature-board-a.png and feature-board-b.png in` 加上本課資料夾路徑，補上同資料夾的原圖。若顯示 ORB found no descriptors 或 No cross-check matches，先用教材原圖和預設點數再試。

```python
from pathlib import Path

import cv2

folder = Path.home() / 'ba5077' / 'chapters' / 'ch33-orb'
image_a = cv2.imread(str(folder / "feature-board-a.png"))
image_b = cv2.imread(str(folder / "feature-board-b.png"))
if image_a is None or image_b is None:
    raise FileNotFoundError(f"Put feature-board-a.png and feature-board-b.png in {folder}")
gray_a = cv2.cvtColor(image_a, cv2.COLOR_BGR2GRAY)
gray_b = cv2.cvtColor(image_b, cv2.COLOR_BGR2GRAY)

detector = cv2.ORB_create(nfeatures=1200)
keys_a, desc_a = detector.detectAndCompute(gray_a, None)
keys_b, desc_b = detector.detectAndCompute(gray_b, None)
if desc_a is None or desc_b is None:
    raise RuntimeError("ORB found no descriptors")
matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = sorted(matcher.match(desc_a, desc_b), key=lambda item: item.distance)
if not matches:
    raise RuntimeError("No cross-check matches")
result = cv2.drawMatches(
    image_a, keys_a, image_b, keys_b, matches[:30], None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS,
)
output = folder / "ch33-orb-matches.png"
if not cv2.imwrite(str(output), result):
    raise OSError(f"Cannot save {output.name}")
print("ORB keypoints:", len(keys_a), len(keys_b))
print("ORB cross-check matches:", len(matches))
print("saved:", output.name)
```

ORB 的描述子由一串二進位資訊組成，用 Hamming 距離數出不同的位元。nfeatures 設定想保留的點數上限。重複圖案容易產生看似相近、位置卻不對的候選。

<!-- INSTRUCTOR_NOTE -->

## Python 套件載入失敗時

**前面成功即可跳過。** 若顯示 No module named cv2，在 Pi 的「終端機」貼下方指令區塊：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK 表示這個環境能載入 OpenCV。 回 Thonny 對照同一個執行檔，按紅色停止鍵後再試。若終端機也找不到 cv2 或 Python，回第 11 章補做建置。

## 想跟 SIFT 再比一次

**前面成功即可跳過。** 開第 32 章的 ch32-sift-matches.png 和這章的結果圖，看看哪些記號兩邊都連到。點數上限與距離算法不同，候選數不宜直接當準確率。

## 想只下載本章的程式

**前面成功即可跳過。** 若手邊已有輸入圖片、只缺程式，在 Pi「終端機」貼下方指令區塊：

```bash
curl -fL --create-dirs -o "$HOME/ba5077/chapters/ch33-orb/match_orb.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch33-orb/match_orb.py"
```

在檔案管理員確認檔案已出現在 `~/ba5077/chapters/ch33-orb/match_orb.py`。把本課的輸入圖片放在同一個資料夾。若顯示 404，核對本課 GitHub 檢視連結與檔名。下載到同一位置會更新原有檔案，請先保留改過的練習。

**換你試試。** 在練習副本把 nfeatures 從 1200 改為 600，觀察 Shell 候選數和結果圖的差別。
