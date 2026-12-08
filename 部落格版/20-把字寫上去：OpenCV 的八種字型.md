# 20｜把字寫上去：OpenCV 的八種字型

用 OpenCV 把同一句英文寫成八種字型。存圖後比一比哪些字比較容易辨認。

## 本課檔案與環境

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

- 使用環境：~/venvs/aiot-cv
- 本機範例：`~/ba5077/chapters/ch20-fonts/draw_fonts.py`
- [GitHub 檢視 draw_fonts.py](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch20-fonts/draw_fonts.py)

畫布由程式產生，不需要輸入圖片。

## 在 Thonny 執行

確認 Pi 桌面的 Thonny 右下角已切到 aiot-cv。若路徑不對，點右下角，依第 00 章選自己的執行檔，再按紅色停止鍵。例如帳號為 student 時是 `/home/student/venvs/aiot-cv/bin/python`，請換成你自己 `echo $HOME` 顯示的路徑。用「File（檔案）→ Open（開啟）」選上方範例，再按綠色 Run（執行）鍵。找不到範例時，先檢查 ba5077 的位置，或用本章下方的單檔下載。

Shell 印 fonts drawn: 8 和 saved: True，並出現「Fonts」視窗。點視窗後按任意鍵，或等約 60 秒。用檔案管理員按 Ctrl+L，貼上 Shell 印出的 folder 路徑，例如 /tmp/ba5077-ch20-a1b2c3d4，再開 fonts.png。完整路徑看起來像 /tmp/ba5077-ch20-a1b2c3d4/fonts.png。每次資料夾不同。若 saved: False，先查暫存空間與寫入權限。

```python
from pathlib import Path
from tempfile import mkdtemp
import cv2
import numpy as np

folder = Path(mkdtemp(prefix='ba5077-ch20-'))
image = np.full((600, 700, 3), 255, dtype=np.uint8)
fonts = [
    ('SIMPLEX', cv2.FONT_HERSHEY_SIMPLEX),
    ('PLAIN', cv2.FONT_HERSHEY_PLAIN),
    ('DUPLEX', cv2.FONT_HERSHEY_DUPLEX),
    ('COMPLEX', cv2.FONT_HERSHEY_COMPLEX),
    ('TRIPLEX', cv2.FONT_HERSHEY_TRIPLEX),
    ('COMPLEX_SMALL', cv2.FONT_HERSHEY_COMPLEX_SMALL),
    ('SCRIPT_SIMPLEX', cv2.FONT_HERSHEY_SCRIPT_SIMPLEX),
    ('SCRIPT_COMPLEX', cv2.FONT_HERSHEY_SCRIPT_COMPLEX),
]
for index, (name, font) in enumerate(fonts):
    cv2.putText(image, f'{name}: OpenCV', (15, 60 + index * 70), font, 0.8, (0, 0, 0), 1, cv2.LINE_AA)
print('fonts drawn:', len(fonts))
print('saved:', cv2.imwrite(str(folder / 'fonts.png'), image))
print('folder:', folder)
cv2.namedWindow('Fonts', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Fonts', 700, 450)
cv2.imshow('Fonts', image)
print('Window open', flush=True)
cv2.waitKey(60000)
cv2.destroyAllWindows()
print('Window closed')
```

putText 每次指定一種字型。座標是文字基準線左側的位置，每列向下移 70 像素。這組字型用於英文，繁體中文需要支援中文的字型與工具。

<!-- INSTRUCTOR_NOTE -->

## 執行失敗時先檢查環境

**前面成功即可跳過。** 如果看到 No module named cv2，在 Pi 的「終端機」執行這個匯入檢查：

```bash
"$HOME/venvs/aiot-cv/bin/python" -c "import cv2; print('OK')"
```

看到 OK，就回 Thonny 確認右下角選的是同一個環境。若找不到 Python 或 cv2，回第 11 章建置 aiot-cv 後重試。 若沒有視窗，確認 Thonny 開在 Pi 桌面或完整遠端桌面，並檢查視窗是否被編輯器蓋住。若 Shell 有 saved: True，仍可用上方的路徑驗收輸出。

## 想只下載主程式

**前面成功即可跳過。** 若還缺 .py，在 Pi 的「終端機」下載：

```bash
curl -fL -o "$HOME/draw_fonts.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch20-fonts/draw_fonts.py"
```

用檔案管理員確認 `~/draw_fonts.py`。若回傳 404，回上面的 GitHub 檢視核對檔名。這個區塊會更新同名檔，先保留自己的練習。

**換你試試。** 在練習副本把字體大小從 0.8 改成 1.0，觀察哪些字先碰到右邊。
