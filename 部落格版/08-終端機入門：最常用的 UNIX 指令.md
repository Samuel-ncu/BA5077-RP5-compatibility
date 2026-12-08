# 08｜終端機入門：最常用的 UNIX 指令

今天在 Pi 上留一張文字筆記，再把它搬到另一個資料夾，有需要時也能打包、解開並比對。打開 Pi 的「終端機」，每次貼上一個指令區塊，確認結果再往下做。

## 先建立自己的練習資料夾

`~` 代表你的家目錄。帳號是 `pi` 就是 `/home/pi`，是 `student` 就是 `/home/student`；不確定的話，在終端機輸入 `echo $HOME` 看看。在選檔視窗要貼完整路徑時，把開頭的 `~` 換成 `echo $HOME` 顯示的路徑，後面的資料夾和檔名照留。

```bash
mktemp -d "$HOME/ba5077-ch08-XXXXXX"
```

成功會印出一行完整路徑，結尾像 `ba5077-ch08-a1B2c3`，最後六碼每個人都不一樣。記下最後的資料夾名稱。若顯示 Permission denied，確認終端機用的是自己的帳號。

```bash
cd "$HOME/ba5077-ch08-a1B2c3"
```

把範例中的 `ba5077-ch08-a1B2c3` 換成剛才印出的資料夾名稱，保留 `$HOME/` 和引號。若出現 `No such file or directory`，核對最後六碼。

```bash
pwd
```

它應印出剛建好的完整路徑，最後的資料夾名稱與 `mktemp` 印的一樣，例如 `ba5077-ch08-a1B2c3`。若路徑不同，先回上一格切換。下面的相對檔名都從這裡開始找。

## 寫一行文字，再把它搬走

```bash
echo 'Hello AIoT' > note.txt
```

寫完會回到提示符號。大於符號會把文字寫進檔案，請在剛建立的空資料夾執行。若看到 Permission denied，先確認所在位置。

```bash
mkdir archive
```

成功會回到提示符號。若顯示 File exists，確認是否已做過這一步。

```bash
mv -i note.txt archive/renamed.txt
```

成功會回到提示符號。若出現覆寫詢問，先輸入 n，檢查是否做了同一遍。

```bash
grep -n 'AIoT' archive/renamed.txt
```

看到 1:Hello AIoT，就表示找到了第一行。若顯示 No such file or directory，先核對 archive 下的檔名和大小寫。

<!-- INSTRUCTOR_NOTE -->

## 把小資料夾交給同學時

**前面成功即可跳過。** 需要交付一個檔案時，再練習打包與還原。請留在同一個練習資料夾。

```bash
tar -czf bundle.tar.gz archive
```

成功會回到提示符號。若顯示 Cannot stat，確認 archive 在目前位置。這個指令會更新同名壓縮包。

```bash
tar -tzf bundle.tar.gz
```

清單中應有 archive/renamed.txt。若無法開啟壓縮包，先核對檔名，不要繼續解開。

```bash
mkdir restored
```

成功會回到提示符號。若出現 File exists，先確認之前是否做過還原，並改用新的練習資料夾，避免覆寫舊結果。

```bash
tar -xzf bundle.tar.gz -C restored
```

成功會回到提示符號。若顯示找不到 restored，回到上一格建立資料夾。

```bash
cmp archive/renamed.txt restored/archive/renamed.txt
```

比對相同時直接回到提示符號。若顯示不同的行與位元位置，確認原檔是否在壓縮之後又編輯過。

## 想知道檔案權限或磁碟容量時

**前面成功即可跳過。** 和同學共用前，可以在自己的練習資料夾查看筆記檔的權限：

```bash
ls -l archive/renamed.txt
```

開頭可能顯示 -rw-r--r--，其中檔案擁有者的 rw 表示可以讀和寫。若找不到檔案，先回到移動步驟確認檔名。這次查看純文字即可，不需替它加上執行權限。

**前面成功即可跳過。** 只有在想確認系統磁碟空間時，才執行：

```bash
df -h /
```

看 Avail 欄，例如 18G 代表剩約 18 GB。若只看到檔案清單，確認你貼的是這一格，而非前一個查看檔案的區塊。

**換你試試。** 用同一個搜尋區塊把 AIoT 改成 Pi，觀察沒有符合結果時，終端機如何顯示。
