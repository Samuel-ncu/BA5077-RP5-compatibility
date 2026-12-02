# 04｜動手安裝 Raspberry Pi OS：用 Imager 燒錄與第一次開機

今天用備用 microSD 卡裝一套 Raspberry Pi OS，讓 Pi 開到桌面。準備另一台電腦、讀卡機、備用卡，以及 Pi 的螢幕、鍵盤和滑鼠。

**前面成功即可跳過寫卡。** 如果課堂的 Pi 已能開進 Trixie 桌面，直接做下方「在 Pi 上確認版本」。寫卡會清除目標卡上的資料。使用有資料的卡之前，請先備份並確認老師同意更換。

## 在 Imager 選對機型、系統和卡片

1. 在有網路的電腦打開 [Raspberry Pi Imager 官方下載頁](https://www.raspberrypi.com/software/)，選自己的 Windows、macOS 或 Linux 版本，安裝並開啟。
2. 在「Device」選 Raspberry Pi 5，在「OS」選 Raspberry Pi OS (64-bit) 桌面版。先讀清單說明，確認是 Debian Trixie。Lite 沒有本課要用的桌面。
3. 插入備用卡，在「Storage」看讀卡機名稱與容量。例如裝在 USB 讀卡機的 32 GB microSD，可能顯示約 29 GB。若分不出是哪顆，在寫入前拔下讀卡機，確認哪個選項消失，插回後再選。

## 讓第一次開機用自己的帳號

在「Customisation」設定能辨認的主機名稱，例如 `ba5077-pi01`，並建立自己的使用者，例如 `student`。密碼由你自己設定。時區可選 `Asia/Taipei`；用 Wi-Fi 的同學可在無線網路頁選台灣區域並填實際網路名稱與密碼。要做第 05 章的遠端登入，就在遠端存取頁啟用 SSH。課堂使用密碼登入時選密碼驗證；若老師提供公鑰，依課堂選項設定。

## 看完寫入確認畫面再按下去

在寫入頁核對「Raspberry Pi 5」「Trixie 桌面版」和選定卡片。確認這張卡的資料可以清除，再按「Write」。等 Imager 完成寫入與驗證，再移除卡片。若出現寫入或驗證錯誤，重新插好讀卡機再試；仍失敗就換一張備用卡。

Pi 還沒插電時，放入備用卡並接好螢幕、鍵盤和滑鼠。插上電源，等桌面或登入畫面出現。用剛才建立的帳號登入。若無畫面，先檢查螢幕輸入源與卡片是否插妥。

## 在 Pi 上確認版本

在 Pi 桌面打開「終端機」：

```bash
grep '^VERSION_CODENAME=' /etc/os-release
```

看到 `VERSION_CODENAME=trixie` 就確認完成。若是其他版本，先記下結果，回到 Imager 的「OS」核對選項。

<!-- INSTRUCTOR_NOTE -->

**換你試試。** 和同學比對同樣容量的讀卡機與另一顆磁碟，指出哪兩個線索能幫你在按「Write」前認出目標卡。

[Imager 操作畫面參考](https://www.raspberrypi.com/documentation/computers/imager.html)
