# 06｜遠端看見 Pi 的桌面：wayvnc 與 VNC Viewer

這次從 Windows 操作 Pi 的桌面。先讓 Pi 登入 Raspberry Pi OS 桌面，再把 Pi 和 Windows 筆電接到同一個允許互連的課堂網路。

## 讓 Pi 接受桌面連線

在 Pi 左上角點 Raspberry Pi 圖示，進到「Preferences → Control Centre → Interfaces」。把「VNC」切到開啟，關閉設定視窗。若看不到「Control Centre」，可在終端機開啟設定選單：

```bash
sudo raspi-config
```

選「Interface Options → VNC」，選「Yes」，最後按「Finish」。完成後應看到 VNC 已啟用。若 Pi 只有文字介面，先與老師核對第 04 章是否裝了桌面版。

在 Pi 的終端機查地址：

```bash
hostname -I
```

例如顯示 192.168.1.42，記下自己螢幕上的課堂網路地址。若沒有地址，先點右上角網路圖示確認已連線。

## 從 Windows 看見 Pi 的桌面

在 Windows 安裝老師指定的 VNC Viewer。打開後，在頂端的地址欄輸入 Pi 的地址，例如 192.168.1.42，再按 Enter。若第一次連線詢問是否信任對方，先和老師核對這是你的 Pi。登入時用 Pi 的帳號，例如 student，並輸入該帳號的密碼。

視窗出現 Pi 桌面後，打開左上角的 Raspberry Pi 選單。若 Pi 接著螢幕，可以請同學確認兩邊看到同一個選單。若顯示連線逾時，先核對兩台電腦是否在同一網路，以及 Viewer 輸入的地址和 Pi 的輸出是否一致。

VNC Viewer 把你的滑鼠和鍵盤動作送給 Pi，再把變動的畫面傳回 Windows。Pi 上正在顯示的桌面就是你控制的畫面。

<!-- INSTRUCTOR_NOTE -->

## 教室另用 Raspberry Pi Connect 時

**前面成功即可跳過。** 若老師指定使用 Connect，先在 Pi 開啟 Connect 並登入老師允許使用的帳號。保持 Pi 已登入桌面。在 Windows 瀏覽器開啟 [Raspberry Pi Connect](https://connect.raspberrypi.com/)，用同一帳號登入，從裝置清單選 Pi，再按「Screen sharing」。看到桌面就可以操作。若只有「Remote shell」，回 Pi 確認桌面已登入且開啟螢幕分享。

**換你試試。** 關閉 Windows 的遠端視窗，再連回 Pi，看看原本打開的選單或視窗是否仍在。

[官方 VNC 設定](https://www.raspberrypi.com/documentation/computers/remote-access.html) · [官方 Connect 指南](https://www.raspberrypi.com/documentation/services/connect.html)
