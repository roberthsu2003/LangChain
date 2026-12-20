[課程總覽](../../README.md) › [第 10 章 實戰部署](./README.md) › 03 前端方案二：Vercel 網頁前端

**學習進度**：[總覽](./README.md) ➔ [01 Python 後端](./01_python_backend.md) ➔ [02 LINE 前端](./02_line_bot.md) ➔ **03 Vercel 網頁前端**

# 03 前端方案二：Vercel 網頁前端

**本章導覽** ｜ [為什麼選擇 Vercel 部署前端](#為什麼選擇-vercel-部署前端) ｜ [前端程式碼說明](#前端程式碼說明) ｜ [部署到 Vercel 步驟](#部署到-vercel-步驟) ｜ [安全設定：鎖定 CORS 來源](#安全設定鎖定-cors-來源) ｜ [自我檢核](#自我檢核)

## 為什麼選擇 Vercel 部署前端

除了 LINE 聊天機器人之外，很多職場情境需要一個「專屬的網頁操作介面」（例如讓部門同事開啟連結就能輸入資料產生報告）。

**Vercel** 提供免費的靜態網頁與前端託管服務，只要連結 GitHub 就能自動部署並獲得全球 HTTPS 網址。本課程在 `講義/6_deployment/frontend/` 資料夾提供一個零相依套件、不需安裝 Node.js 也能直接上線的現代化聊天網頁。

---

## 前端程式碼說明

開啟 [frontend/index.html](./frontend/index.html)，核心邏輯是透過瀏覽器內建的 `fetch()` 向你的 Python FastAPI 後端發送請求：

```javascript
const res = await fetch(apiUrl, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-Access-Code": accessCodeInput.value.trim(),
  },
  body: JSON.stringify({ message }),
});
const data = await res.json();
```

- **預設後端網址**：畫面上方預設為 `http://localhost:8000/api/chat`（方便在本機直接開啟測試）；正式部署前，建議直接修改 `index.html` 中 `<input id="apiUrl" ...>` 的 `value`，將它換成你的 Render 正式網址（例如 `https://你的服務.onrender.com/api/chat`）。
- **通行碼**：使用者在畫面輸入通行碼，再由 `X-Access-Code` 標頭送到後端檢查。請勿把通行碼寫進 `index.html`，因為任何人都能檢視網頁原始碼。
- **為什麼不用寫進階框架**：純 HTML/CSS/JavaScript 就能運作，讓沒有前端經驗的 Python 學生也能完全看懂每一行程式。

---

## 部署到 Vercel 步驟

1. 確認你已將修改好預設 `apiUrl` 的 `講義/6_deployment/frontend/` 推送到 GitHub 儲存庫。
2. 前往 [Vercel](https://vercel.com/) 並使用 GitHub 帳號登入。
3. 點選 `Add New...` → `Project`，從清單選擇你的課程 GitHub 儲存庫並按下 `Import`。
4. 在專案設定畫面中，找到 **Root Directory** 欄位，點選 `Edit` 並指定為：

```text
講義/6_deployment/frontend
```

5. 其他建置設定保持預設（Framework Preset 選 `Other`），點選 `Deploy`。
6. 等待部署完成後，Vercel 會提供一組 `https://xxxx.vercel.app` 的正式網址。

---

## 安全設定：鎖定 CORS 來源

網站正式上線後，建議回到 Render 的環境變數設定，將 `ALLOWED_ORIGINS` 從 `*` 改為你剛拿到的 Vercel 網址（例如 `https://my-langchain-app.vercel.app`），讓瀏覽器只允許你的前端網頁跨來源呼叫後端 API。

> **注意**：CORS 只約束瀏覽器，無法阻擋他人用程式直接呼叫後端。真正的保護來自後端的 `CHAT_ACCESS_CODE` 與用量上限，公開部署時請務必設定通行碼。

> **常見問題排除**：
> - **網頁出現 `CORS` 相關錯誤**：檢查 Render 的 `ALLOWED_ORIGINS` 是否與 Vercel 網址完全一致（注意開頭要有 `https://`，結尾**不要**加斜線 `/`）。
> - **出現「通行碼錯誤或未填寫」**：確認輸入內容與 Render 的 `CHAT_ACCESS_CODE` 完全一致。
> - **出現「已達使用次數上限」**：稍候一分鐘再試；若仍出現，表示已達 24 小時上限，可調整 Render 的 `DAILY_LIMIT`。
> - **送出後出現 `Failed to fetch`**：確認後端網址結尾有加上 `/api/chat`，並先開新分頁測試 `/health` 確認 Render 服務沒有在休眠中。

[↑ 回到本章導覽](#03-前端方案二vercel-網頁前端)

---

## 自我檢核

1. 用瀏覽器開啟 Vercel 產生的 `https://xxxx.vercel.app` 網址，畫面正常顯示「LangChain AI 職場助理」。
2. 填入你在 Render 設定的通行碼，並在輸入框填寫一個職場問題（例如「請幫我寫一封會議延期通知」），按下送出提問後成功顯示來自 Python 後端的繁體中文回覆。
3. 確認自己已經同時擁有 **手機 LINE 機器人** 與 **Vercel 公開網頁** 兩個可實際分享給他人使用的成品！

---

[⬅️ 上一章：02 LINE 官方帳號](./02_line_bot.md) ｜ [🏠 回第 10 章總覽](./README.md) ｜ [🏠 回課程總覽](../../README.md)
