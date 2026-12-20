[課程總覽](../../README.md) › [第 10 章 實戰部署](./README.md) › 01 建立與部署 Python 後端

**學習進度**：[總覽](./README.md) ➔ **01 Python 後端** ➔ [02 LINE 前端](./02_line_bot.md) ➔ [03 Vercel 網頁前端](./03_vercel_web.md)

# 01 建立與部署 Python 後端

**本章導覽** ｜ [工作情境與後端設計](#工作情境與後端設計) ｜ [本機啟動與測試](#本機啟動與測試) ｜ [讀懂後端程式](#讀懂後端程式) ｜ [部署到 Render 雲端平台](#部署到-render-雲端平台) ｜ [自我檢核](#自我檢核)

## 工作情境與後端設計

當你要把 AI 助理交給大家使用時，不能只讓程式跑在自己的 Jupyter Notebook 裡，必須有一個 24 小時待命的網路 **伺服器（Server）**。

本步驟使用輕量高效的 Python 框架 **FastAPI** 包裝你的 LangChain 邏輯（程式碼位於 [backend/app.py](./backend/app.py)），並同時開放兩個對外窗口：

- `POST /api/chat`：給 Vercel 網頁前端呼叫，傳入 JSON 問題並回傳 AI 解答。
- `POST /line/webhook`：給 LINE 平台傳送使用者訊息事件，驗證簽章後透過 LINE 回覆。

---

## 本機啟動與測試

1. **切換到後端資料夾並安裝套件**：

```bash
cd 講義/6_deployment/backend
pip install -r requirements.txt
```

2. **建立 `.env` 環境變數檔**：複製 [backend/.env.example](./backend/.env.example) 為 `.env`，並填入你的 `GOOGLE_API_KEY`。
3. **啟動 FastAPI 開發伺服器**：

```bash
uvicorn app:app --reload --port 8000
```

4. **開啟瀏覽器測試文件**：前往 `http://localhost:8000/docs`，即可看到 FastAPI 自動產生的互動式測試畫面，點選 `/health` 或 `/api/chat` 按下 `Try it out` 測試是否正常回傳。

---

## 讀懂後端程式

開啟 [backend/app.py](./backend/app.py)，重點包含三個部分：

- **跨來源設定（CORS）**：透過 `CORSMiddleware` 允許不同網域的 Vercel 網頁呼叫本後端 API。正式上線時，建議把 `ALLOWED_ORIGINS` 環境變數改為你的 Vercel 正式網址。
- **LangChain 核心函式 `build_chain()`**：從環境變數讀取 `GOOGLE_API_KEY`（**切勿將金鑰寫死在程式碼中**），並用 `prompt | llm | StrOutputParser()` 串接成鏈。若未來要換成你自己的 **檢索增強生成（RAG）** 知識庫，只需修改 `ask_ai()` 函式內容即可，兩個前端完全不用改寫。
- **LINE Webhook 預留檢查**：若尚未設定 `LINE_CHANNEL_SECRET`，程式仍可正常啟動並服務網頁 API，方便分段測試。

[↑ 回到本章導覽](#01-建立與部署-python-後端)

---

## 部署到 Render 雲端平台

1. 將你的專案推送（Push）到 GitHub 儲存庫（確認 `.env` 已被 `.gitignore` 排除，不可上傳金鑰）。
2. 註冊並登入 [Render](https://render.com/)，點選 `New +` → `Web Service`，連結你的 GitHub 儲存庫。
3. 填入以下部署設定：
   - **Root Directory**：`講義/6_deployment/backend`
   - **Runtime**：`Python 3`
   - **Build Command**：`pip install -r requirements.txt`
   - **Start Command**：`uvicorn app:app --host 0.0.0.0 --port $PORT`
4. 在 `Environment Variables` 區塊新增環境變數 `GOOGLE_API_KEY`（若同時要接 LINE，可於下一步再補上 LINE 變數）。
5. 點選 `Create Web Service` 等待建置完成，畫面會顯示一組 `https://xxxx.onrender.com` 的專屬網址。

> **常見問題排除**：Render 免費方案在閒置一段時間後會自動休眠，第一次喚醒請求可能會等待數十秒；此屬免費方案正常現象，重整一次即可恢復。

---

## 自我檢核

1. 在瀏覽器開啟 `https://你的服務網址.onrender.com/health`，畫面成功印出 `{"status":"ok"}`。
2. 在終端機或 FastAPI `/docs` 頁面測試呼叫 `POST /api/chat`，傳入 `{"message": "你好"}`，成功收到 AI 的繁體中文回覆。

---

[🏠 回第 10 章總覽](./README.md) ｜ [下一章：02 LINE 官方帳號前端 ➔](./02_line_bot.md)
