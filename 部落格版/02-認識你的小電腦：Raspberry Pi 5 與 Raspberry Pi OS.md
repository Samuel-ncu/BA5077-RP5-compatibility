# 02｜認識你的小電腦：Raspberry Pi 5 與 Raspberry Pi OS

打開 Raspberry Pi 桌面上的「終端機」。今天先確認手上這台 Pi 的型號，然後記下系統和資源資料。終端機可以貼入下方每個指令區塊，按 Enter 後等結果出現。

**本次先做觀察。** 還沒有可開機的 Pi，就和同學看老師示範並記錄結果。完成第 04 章後，再回來用自己的 Pi 做一次。

## 問 Pi 自己的型號

```bash
tr -d '\000' < /proc/device-tree/model
```

看到類似 `Raspberry Pi 5 Model B Rev 1.0` 就記下型號。版本尾碼可能不同。如果看到找不到檔案，先確認你面前是 Pi 的「終端機」，而且沒有在 Windows PowerShell 裡操作。

## 確認這學期用的系統

```bash
grep '^PRETTY_NAME=' /etc/os-release
```

在課程目標系統上，這一行會提到 Debian 13 或 `trixie`。若顯示其他版本，請記下完整一行，和老師核對第 04 章要選的系統。

```bash
python3 --version
```

會看到例如 `Python 3.13.5` 的一行。小版本可能不同。若顯示找不到 `python3`，先記下前一步的系統名稱，確認正在用 Pi 的桌面系統。

## 看懂這台 Pi 能做多少事

處理器負責計算，記憶體放正在用的資料，儲存裝置保存關機後還要留下的檔案。

```bash
uname -m
```

看到 `aarch64` 表示目前是 64 位元 ARM 系統。若出現別的名稱，例如 `x86_64`，請確認終端機開在 Pi 上。

```bash
getconf _NPROCESSORS_ONLN
```

Pi 5 一般會顯示 `4`。若不同，先回到開頭確認型號，記下實際讀到的值。

```bash
free -h
```

在 `Mem:` 這列看 `total` 和 `available`。例如 `7.9Gi` 是記憶體總量，不同機器會不同。如果找不到 `Mem:`，先確認指令是在 Pi 終端機執行。

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

例如 `mmcblk0` 是 microSD 裝置，`SIZE` 顯示整張卡的大小。若看到的是 `nvme0n1`，看它下方哪個分割區的掛載位置是 `/`，就能辨認目前系統從哪個裝置啟動。

<!-- INSTRUCTOR_NOTE -->

**換你試試。** 啟動一個桌面程式後，再跑同一個記憶體指令區塊，比較 `available` 有沒有改變。
