# 09｜在終端機裡改檔案：nano 與 vi

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

今天用兩個編輯器各存一份文字。請先完成第 08 章的空資料夾步驟，讓終端機留在自己的練習資料夾。例如 `~/ba5077-ch08-a1B2c3`。

## 用 nano 存下一行

```bash
nano nano-note.txt
```

看到編輯區和底部的快捷鍵提示，輸入 Hello from nano。按 Ctrl+O 寫入，再按 Enter 確認 nano-note.txt。底部出現已寫入一行的提示後，按 Ctrl+X 離開。若看到 Permission denied，先取消寫入並回自己的練習資料夾。

```bash
cat nano-note.txt
```

看到 Hello from nano 就存對了。如果找不到檔案，回 nano 檢查按 Ctrl+O 後確認的檔名。

## 這次換 vi

```bash
vi vi-note.txt
```

開啟後先按 i 再輸入 Hello from vi。通常底部會看到 INSERT。按 Esc 回到下指令的狀態，接著按冒號鍵，在底部輸入 wq，再按 Enter 存檔離開。若按字母時只看到游標移動，再按一次 i 並確認文字已出現。若誤開舊檔且還沒修改，按 Esc，再按冒號鍵、輸入 q 並按 Enter，換一個未使用的檔名重開。

```bash
cat vi-note.txt
```

看到 Hello from vi 就完成。若畫面仍停留在 vi，先按 Esc，再在底部以冒號開頭輸入 wq，看到終端機提示符號後才執行這格。

nano 把存檔和離開的鍵列在底部。vi 先用 i 切到可以輸入文字的狀態，用 Esc 切回下指令的狀態。這兩個狀態不同，按鍵結果也會不同。

<!-- INSTRUCTOR_NOTE -->

**換你試試。** 重新開啟任一檔，加一行自己的文字。存檔後重用下方讀取區塊，確認舊的一行還在，新的一行也看得到。若編輯的是 vi 檔，請把檔名換成 vi-note.txt。

```bash
cat nano-note.txt
```

看到兩行才算完成。若只剩一行，重新打開檔案並把新的一行加到舊文字的後面。
