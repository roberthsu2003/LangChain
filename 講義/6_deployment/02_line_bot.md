[課程總覽](../../README.md) › [第 10 章 實戰部署](./README.md) › 02 前端方案一：LINE 官方帳號

**學習進度**：[總覽](./README.md) ➔ [01 Python 後端](./01_python_backend.md) ➔ **02 LINE 前端** ➔ [03 Vercel 網頁前端](./03_vercel_web.md)

# 02 前端方案一：LINE 官方帳號

**本章導覽** ｜ [前置觀念：LINE Messaging API](#前置觀念line-messaging-api) ｜ [申請 LINE Bot 金鑰與設定](#申請-line-bot-金鑰與設定) ｜ [本機開發測試（ngrok）](#本機開發測試ngrok) ｜ [正式連線至雲端後端](#正式連線至雲端後端) ｜ [自我檢核](#自我檢核)

## 前置觀念：LINE Messaging API

在職場上讓員工或客戶「在 LINE 裡面直接問 AI」是最無痛的推廣方式，因為大家都已經有 LINE 帳號，完全不用額外下載 App。

> **重要提醒**：舊版的 LINE Notify 已停止服務，現在開發 LINE 機器人一律使用 **LINE Messaging API**。運作方式為：使用者傳訊息 → LINE 伺服器透過 **網路掛鉤（Webhook）** 通知你的 Python 後端 → 後端驗證 `X-Line-Signature` 簽章確認訊息確實來自 LINE → 呼叫 LangChain 產生答案並回覆給使用者。

---

## 申請 LINE Bot 金鑰與設定

1. 前往 [LINE Developers Console](https://developers.line.biz/console/) 登入你的 LINE 帳號。
2. 建立一個新的 Provider（提供者名稱，例如「我的 AI 助理」）。
3. 點選 `Create a new channel` → 選擇 **Messaging API**，依指示填寫頻道名稱與分類並完成建立。
4. 取得兩個關鍵金鑰並妥善保存（切勿公開外流）：
   - **Channel Secret**：在 `Basic settings` 分頁找到並複製。
   - **Channel Access Token**：切到 `Messaging API` 分頁，拉到最下方點選 `Issue` 發行長效權杖並複製。
5. 在同一個 `Messaging API` 分頁中，建議將 **Auto-reply messages（自動回覆訊息）** 設為 `Disabled`，避免機器人同時出現官方罐頭回覆。

---

## 本機開發測試（ngrok）

如果後端還沒部署到雲端，想先在自己電腦測試 LINE Webhook，可以使用 `ngrok` 產生一組暫時的 HTTPS 公開網址：

1. 確認本機 `.env` 已填入 `LINE_CHANNEL_SECRET` 與 `LINE_CHANNEL_ACCESS_TOKEN`，並已啟動 `uvicorn app:app --reload --port 8000`。
2. 在另一個終端機視窗執行：

```bash
ngrok http 8000
```

3. 複製 `ngrok` 顯示的 `https://xxxx.ngrok-free.app` 網址，加上後端路徑組成完整 Webhook 網址：`https://xxxx.ngrok-free.app/line/webhook`。

---

## 正式連線至雲端後端

1. 回到你在 [01 建立與部署 Python 後端](./01_python_backend.md) 建立的 Render 服務，進入 `Environment` 分頁新增兩個環境變數：
   - `LINE_CHANNEL_SECRET`
   - `LINE_CHANNEL_ACCESS_TOKEN`
2. 儲存後等待 Render 重新部署完成。
3. 前往 LINE Developers Console 的 `Messaging API` 分頁，在 **Webhook URL** 填入：

```text
https://你的Render網址.onrender.com/line/webhook
```

4. 點選 `Verify` 確認顯示 `Success`，並將下方的 **Use webhook** 開關打開。

> **常見問題排除**：
> - **按下 `Verify` 出現 `400` 或失敗**：檢查 Webhook 網址結尾是否正確拼寫為 `/line/webhook`，以及 `LINE_CHANNEL_SECRET` 是否與後台一致。
> - **傳訊息給機器人完全沒反應**：確認 **Use webhook** 開關已開啟，且 `LINE_CHANNEL_ACCESS_TOKEN` 沒有多餘空白。

[↑ 回到本章導覽](#02-前端方案一line-官方帳號)

---

## 自我檢核

1. 掃描 LINE Developers Console `Messaging API` 頁面的 QR Code，將機器人加為好友。
2. 在 LINE 聊天室傳送「請幫我用三點介紹什麼是 RAG」，機器人能在幾秒內回覆完整的繁體中文解答（不再出現預設罐頭訊息）。

---

[⬅️ 上一章：01 Python 後端](./01_python_backend.md) ｜ [🏠 回第 10 章總覽](./README.md) ｜ [下一章：03 Vercel 網頁前端 ➔](./03_vercel_web.md)
