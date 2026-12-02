# 07｜把 Pi 的視窗借到 Windows：MobaXterm 與 X11 轉發

今天讓 Pi 上的一個小視窗顯示在 Windows。先完成第 05 章的 SSH 登入，準備好 Pi 在課堂網路上的地址，以及 Pi 帳號。例如 192.168.1.42 和 student。

## 準備 Pi 上的小視窗程式

在 Pi 桌面的終端機更新套件清單：

```bash
sudo apt update
```

等提示符號出現且沒有 E: 錯誤。若顯示 Temporary failure resolving，先確認 Pi 能開啟網頁，再回來重試。

```bash
sudo apt install -y xauth x11-apps
```

安裝完會回到提示符號。若找不到 x11-apps，先確認上一步更新成功。xauth 協助建立顯示授權，x11-apps 內有這次要開的小時鐘。

## 從 Windows 開啟一個視窗

從 [MobaXterm 官方下載頁](https://mobaxterm.mobatek.net/download.html) 取得老師允許使用的版本。開啟程式，點「Session → SSH」。在「Remote host」填自己的 Pi 地址，例如 192.168.1.42。在「Specify username」填 Pi 帳號，例如 student。到「Advanced SSH settings」確認「X11-Forwarding」有勾選，再按「OK」。若詢問主機指紋，核對第 05 章連線時驗證過的指紋，再登入。

在 MobaXterm 的 Pi 終端機執行：

```bash
printenv DISPLAY
```

看到類似 localhost:10.0，才接著開小視窗。如果沒輸出，先關閉這個 SSH 分頁，確認「X11-Forwarding」已勾選再重連。仍沒輸出時，請老師在 Pi 上確認 SSH 已允許 X11 轉發。這項設定由教室管理者處理。

```bash
xclock
```

Windows 桌面應跳出小時鐘。若顯示 Can't open display，先回到上一步確認 DISPLAY 有值，再確認 MobaXterm 的 X server 已啟動。關閉小時鐘後，終端機會回到提示符號。

SSH 提供連線。X11 轉發讓 Pi 把這一個視窗的畫面送到 Windows 顯示。

<!-- INSTRUCTOR_NOTE -->

## 課堂用其他遠端工具時

**前面成功即可跳過。** 若這台 Windows 電腦由學校管理且未提供 MobaXterm，先看老師示範。第 06 章的 VNC 可做整桌面操作，Raspberry Pi Connect 的「Remote shell」可輸入指令。兩者各有用途，這一章的驗收畫面是 Windows 上獨立的小時鐘。

**換你試試。** 用滑鼠關掉時鐘，再執行同一個指令區塊，確認它可以重新出現。

[MobaXterm 官方操作說明](https://mobaxterm.mobatek.net/documentation.html)
