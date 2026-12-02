# 10｜用 qiv 在終端機開圖片（順便學 apt 安裝）

今天用 qiv 打開一張教材已提供的圖。請在有桌面的 Pi 上操作，並先依第 00 章把教材下載到自己的 ba5077 資料夾。

## 先確認 Pi 能找到圖檔

在桌面「終端機」執行：

```bash
ls "$HOME/ba5077/教材/圖檔/shapes-board.png"
```

看到完整路徑就可以繼續。student 帳號的範例位置是 /home/student/ba5077/教材/圖檔/shapes-board.png。若顯示找不到檔案，回第 00 章確認下載位置。教材放在別處時，把下方指令區塊中的路徑換成你自己的位置，保留引號。

## 準備 qiv

```bash
qiv --version
```

看到 qiv 和版本號，就可跳到「打開圖片」。若出現 command not found，接著做安裝。

**前面成功即可跳過安裝。** 尚未安裝的同學，先更新套件清單：

```bash
sudo apt update
```

看到提示符號且沒有 E: 開頭的錯誤，再執行下一格。若出現 Temporary failure resolving，先確認 Pi 能連網。

```bash
sudo apt install -y qiv
```

安裝完成後回到提示符號，再跑上一個 qiv 版本指令區塊確認。若出現 Unable to locate package qiv，先回上一格確認套件清單已成功更新。

## 打開圖片

維持在 Pi 桌面上的終端機，再執行：

```bash
qiv "$HOME/ba5077/教材/圖檔/shapes-board.png"
```

應看到一個顯示圖形的視窗。按 q 關閉，終端機會回到提示符號。若出現無法開啟顯示畫面的訊息，回 Pi 的桌面終端機操作；也可以在第 06 章已連好的遠端桌面裡打開 Pi 的終端機。

qiv 只負責顯示圖檔。檔名不在目前資料夾時，寫完整路徑就能指出是哪一張。

<!-- INSTRUCTOR_NOTE -->

**換你試試。** 把最後的檔名換成同一資料夾內的 objects-board.png，觀察是否換成另一張圖。若沒有換圖，先確認你改的是指令區塊最後的檔名。
