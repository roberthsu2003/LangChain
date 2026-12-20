# 第 10 章 實戰部署：LINE 與 Vercel 雙前端方案

將你在本機寫好的 Python × LangChain 程式真正部署到雲端，讓同事或客戶只要打開手機 LINE 或瀏覽器網頁就能立即使用。

## 適用情境與環境需求

- **適用對象**：已完成第 4～8 章實作，想把 AI 助理交給真實使用者體驗的學生與開發者。
- **先備知識**：能在本機執行 Python 程式，並已取得 Google Gemini 的 **應用程式介面（API）** 金鑰。
- **為什麼採用「一套 Python 後端 ＋ 雙前端」架構**：
  - Vercel 非常適合託管純靜態網頁或前端介面，但免費方案有 Serverless 函式執行秒數與套件容量限制，較不適合直接塞入完整的 LangChain 與向量資料庫套件。
  - 因此實務上最推薦將 **Python FastAPI ＋ LangChain** 部署在支援完整 Python 環境的雲端平台（例如 Render），再同時提供給 **LINE 官方帳號** 與 **Vercel 網頁** 兩個前端共同呼叫！

---

## 整體部署架構圖解

![Python FastAPI 與 LangChain 後端同時支援 LINE 官方帳號與 Vercel 網頁前端的部署架構圖](./images/deployment-architecture.svg)

---

## 章節導覽

| 步驟 | 主題 | 說明 | 完成後會看到 |
| :--- | :--- | :--- | :--- |
| **第 1 步** | [01 建立與部署 Python 後端](./01_python_backend.md) | 啟動 FastAPI 服務，並部署到雲端平台 Render | 瀏覽器開啟 `/health` 顯示 `{"status": "ok"}` |
| **第 2 步** | [02 前端方案一：LINE 官方帳號](./02_line_bot.md) | 申請 **LINE Messaging API** 並設定 Webhook 連線 | 在手機 LINE 聊天室傳訊，收到 AI 即時回覆 |
| **第 3 步** | [03 前端方案二：Vercel 網頁前端](./03_vercel_web.md) | 將網頁前端部署到 Vercel 並串接後端 API | 取得公開 `.vercel.app` 網址並在網頁完成提問 |

---

## 專案檔案結構

- `backend/app.py`：共用的 Python FastAPI 主程式（提供 `/api/chat` 與 `/line/webhook` 兩個端點）。
- `backend/requirements.txt`：雲端安裝所需的 Python 套件清單。
- `backend/.env.example`：環境變數範本（API 金鑰與 LINE Token）。
- `frontend/index.html` 與 `frontend/vercel.json`：可直接部署到 Vercel 的網頁前端檔案。

---

[⬅️ 上一章：第 9 章 簡單應用範例](../簡單範例/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [開始第 1 步：Python 後端 ➔](./01_python_backend.md)
