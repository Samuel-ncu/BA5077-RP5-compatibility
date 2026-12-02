# 115 學年 zh-TW 課程 VPS 同步紀錄

2026-12-02 已透過 digithouse-vps 核對主機 vmi3431588 與 /opt/fortunetek/current/payload.config.ts。文章 collection 為 blog-posts，content 為 localized richText。站台使用 PostgreSQL，支援 zh-TW、en、ja，並啟用 fallback。後續原文匯出應指定 fallbackLocale: false，並核對租戶及唯一文件 ID。

| 章／slug | 來源 | 修改時間 | 備份 | 公開頁 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| 00／ba5077-raspberry-pi-os-bookworm-vs-trixie | 部落格版/00-導讀：從 Bookworm 到 Trixie，這套教材改了什麼.md（008ea70） | 2026-12-02 10:20:06 台北 | /root/ba5077-00-20261202T021813Z-wMbw/（db.dump、originals/） | HTTP 200、三個環境、兩個程式區塊及 Releases 連結可見 | 單篇授權先公開；實機驗收待辦 |
| 01～56（各 slug 見 STATUS.md 現稿對照） | 部落格版/NN-*.md | — | 同上 | 待驗 | 等待逐章驗收及第 00 章公開頁確認 |

本次只更新 blog-posts ID 298 的 zh-TW content。完整 PostgreSQL dump 已用 pg_restore -l 讀回目錄，另存 57 篇繁中原文與第 00 章 en、ja 原文。寫入後 Local API 回讀與預期相符，en、ja 標題與正文一致。
Gemini 網頁版無法直接抓取兩個網址，改提供瀏覽器讀取的 GitHub 原稿及正式頁文字完成審稿。意見：舊標題、摘要與新正文主題不同；環境表轉清單後不易複製指令；Thonny 段需提供第一個 setup 指令及非固定帳號路徑示例。審查對話：https://gemini.google.com/app/8d91452849e90ad2 。

2026-12-02 10:27:19 台北，第 00 章（slug 同上）依授權更新 zh-TW title、excerpt、content。來源為同一 00 稿，GitHub main 6932140fe52a7bfcb342e7e4032d7b9e0ee9779f；備份 /root/ba5077-00-review-Tyypjh35/db.dump、originals.tar。Local API 比對繁中三欄及英日三欄通過。Chrome 可見新 H1、摘要及獨立安裝與 echo 指令。瀏覽器分頁仍使用原 SEO 標題。新版網址及兩頁文字已送回同一 Gemini 對話；複查確認標題主題與操作順序改善，仍指出摘要與首段重複、環境對照清單及路徑措辭可再調整。此為文字複查，Clean-Room 狀態待驗。

2026-12-02，第 00 章更新繁中正文、摘要、SEO 標題及描述。來源為 GitHub main 3bc77ebd7038b0ba6a2caa90e0bf933333c4bcf9。發布前備份 /root/ba5077-00-final-jWLzinhQ/db.dump 與 originals.tar，pg_restore -l 及 tar 目錄檢查通過。正式頁 HTTP 200，HTML title 為「00｜把課程帶回自己的 Pi」，可見 9 個程式碼區塊，包含三個獨立的環境安裝指令。Local API 回讀核對英日標題、摘要、正文與 SEO 文字一致。原本的 SEO image 空欄表示在英日回讀有結構差異，逐欄比較未發現值變動。

2026-12-02，第 00 章公開繁中正文微調「灰框」用詞，對應 GitHub main e9fef13a87bbde63732f1eee57b66d4d66e9e420。發布前備份 /root/ba5077-00-wording-AACzeg6w/db.dump 與 originals.tar。正式頁與公開 raw 皆回傳 HTTP 200，九個程式碼區塊逐字一致。CMS 差異核對顯示繁中只有正文內容變動。英日回讀的空 SEO 圖片欄仍出現結構差，逐欄值相同。依本次決定，環境對照目前維持清單，CMS 表格待統一處理。
