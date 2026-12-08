# 46｜在 Pi 上跑語言模型：安裝 Ollama

把問題留在教室的 Pi 上，它自己回答得出來嗎？先讓 Ollama 在背景等候，再下載一個小模型，用終端機問它溫度感測器的用途。

## 本課檔案與環境

第 46 章在終端機操作。選做的 Python 範例用系統 Python（`/usr/bin/python3`），可在 Thonny 右下角選它後按工具列的紅色停止鍵。

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

`~/ba5077/chapters/ch46-ollama-local/ask_ollama.py`（[GitHub 檢視](https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/chapters/ch46-ollama-local/ask_ollama.py)）。

## 先看這台 Pi 有沒有 Ollama

在 Pi 的終端機查程式位置。

```bash
command -v ollama
```

有顯示路徑（例如 `/usr/local/bin/ollama`）就跳到「確認服務正在等待」。沒有顯示路徑才做下一節。

## 這台 Pi 還沒裝 Ollama 時

前面成功即可跳過。先下載 [Ollama 官方 Linux 安裝腳本](https://docs.ollama.com/linux) 到自己的資料夾。下載需要連網，安裝需要這台 Pi 的管理權限。

```bash
curl -fL --remove-on-error -o "$HOME/ollama-install.sh" https://ollama.com/install.sh
```

下載完成時，檔案在 `~/ollama-install.sh`。看腳本內容。

```bash
less "$HOME/ollama-install.sh"
```

畫面有安裝腳本的文字後按 q 回終端機。若 `No such file or directory`，先重做下載。確認來源後執行。

```bash
sh "$HOME/ollama-install.sh"
```

完成後，重跑第一節的檢查應會顯示路徑。若出現 `Permission denied` 或要求管理員密碼，請由這台 Pi 的管理員執行安裝。

## 確認服務正在等待

```bash
systemctl is-active ollama
```

看到 `active`，表示管理服務的工具認為它正在運作。若看到 `inactive` 或 `failed`，只在下方排錯段執行啟動指令。

再確認 Pi 本機的 11434 通訊埠有回應。

```bash
curl -fsS http://127.0.0.1:11434/
```

看到 `Ollama is running` 就往下做。若有 `Failed to connect`，先按文末的服務排錯處理。

## 下載模型，再問一句

Pi 5 的記憶體有限，今天用 [SmolLM2 135M 的低記憶體版本](https://ollama.com/library/smollm2:135m-instruct-q4_0)。下載只把模型存到 Ollama，第一次提問還要載入模型。Pi 同時在做影像推論時，回答可能更慢。

```bash
ollama pull smollm2:135m-instruct-q4_0
```

終端機看到 `success` 再提問。若下載因網路中斷而停止，恢復連線後重新執行下載指令。

```bash
ollama run smollm2:135m-instruct-q4_0 "In one sentence, what does a temperature sensor do?"
```

終端機出現英文回答就成功。每次措辭可能不同，也可能答錯，先讀它有沒有提到測量溫度。若說找不到模型，先確認上一節下載完成、名稱完全相同。若記憶體不足，先關掉正在跑 YOLO 或其他模型的程式，再執行同一個小模型。

`127.0.0.1` 是 Pi 自己，`11434` 是服務等候的通訊埠。`pull` 準備模型，`run` 才把問題送去產生答案。本課在 Pi 本機操作。

<!-- INSTRUCTOR_NOTE: 可補充學生第一次看見模型開始回答約等了多久 -->

## 11434 連不上時

前面成功即可跳過。若顯示 `inactive` 或 `failed`，在 Pi 的終端機啟動服務。

```bash
sudo systemctl start ollama
```

回到前面的狀態與通訊埠檢查，應看到 `active` 與 `Ollama is running`。若仍失敗，再看最近的服務訊息。

```bash
sudo journalctl -u ollama -n 15 --no-pager
```

若最後幾行出現 `address already in use`，請管理員確認是否已有手動啟動的 Ollama 或其他程式占用 11434。若顯示找不到服務，回到官方安裝步驟。

## 讓自己的程式提問

前面成功即可跳過。想從 Python 使用 Ollama 時，在 Thonny 開啟 `ask_ollama.py` 按 Run。程式只把問題送到 `http://127.0.0.1:11434/api/generate`，等回答傳回來。

```python
import json
from urllib.request import Request, urlopen

model = 'smollm2:135m-instruct-q4_0'
payload = {
    'model': model,
    'prompt': 'In one short sentence, what does a temperature sensor measure?',
    'stream': False,
    'keep_alive': 0,
    'options': {'temperature': 0, 'num_predict': 60},
}
request = Request('http://127.0.0.1:11434/api/generate',
                  data=json.dumps(payload).encode('utf-8'),
                  headers={'Content-Type': 'application/json'}, method='POST')
print('asking model:', model, flush=True)
with urlopen(request, timeout=180) as response:
    result = json.load(response)
print('model:', result['model'])
print('response:', result['response'].strip())
print('done:', result['done'])
print('done reason:', result.get('done_reason'))
print('generated tokens:', result.get('eval_count'))
print('total seconds:', round(result['total_duration'] / 1_000_000_000, 2))
```

Shell 顯示 `response:` 後面的文字和 `done: True` 就成功。`total seconds:` 後是這次耗時。本例只顯示文字，沒有預覽視窗或輸出檔。若 Shell 出現 `Connection refused`，回到前面的服務與 11434 檢查。最後可改一句英文問題，再比較兩次耗時。

## 只有程式檔缺少時，才單檔下載

前面成功即可跳過。已下載教材但缺少本課程式時，用以下指令單獨補檔。下載後到「檔案管理員」確認檔案出現。若顯示 `404`，核對網址的分支與檔名。

```bash
curl -fL --create-dirs --remove-on-error -o "$HOME/ba5077/chapters/ch46-ollama-local/ask_ollama.py" "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/chapters/ch46-ollama-local/ask_ollama.py"
```
