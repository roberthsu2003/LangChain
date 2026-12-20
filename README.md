# Python × LangChain 實作生成式 AI

從零開始學習 LangChain，將 **大型語言模型（LLM）** 與企業資料、外部工具串接，打造可實際解決職場問題的自動化應用。

## 適用情境與先備知識

- **適用對象**：想把 **生成式人工智慧（Generative AI）** 導入日常工作的開發者與自學者（例如：自動整理文件問答、串接公司知識庫、打造自動執行任務的智慧助手）。
- **先備知識**：具備基礎 Python 語法概念即可；不需具備機器學習或深度學習理論背景。
- **環境需求**：Windows、macOS 或 Linux 電腦，並安裝編輯器（VS Code 或 Cursor）與 Python 環境（可參考 [第 1 章 建立開發環境](./講義/建立langchain開發環境/README.md) 依步驟安裝）。
- **API 金鑰說明**：雲端模型範例需在專案根目錄建立 `.env` 檔填入對應金鑰（如 Gemini 或 OpenAI）；若想先免金鑰練習，可直接從第 3 章的本機 Ollama 開始。

> **💡 進階讀者參考**：如果你已經有開發經驗，想直接了解設計 **代理（Agent）** 的核心思維，建議先閱讀 [有經驗開發者的學習建議](./講義/學習建議.md)。

---

## 學習路徑總覽

![Python × LangChain 四階段學習路徑總覽](./resources/diagrams/langchain-learning-path.svg)

---

## 章節導覽

### 階段 1：基礎概念與環境

| 章節 | 主題 | 說明 | 完成後會看到 |
| :--- | :--- | :--- | :--- |
| **第 0 章** | [何謂 AI 代理](./講義/何謂AIAgent/README.md) | 認識 **工作流（Workflow）** 與 **代理（Agent）** 的核心差異與常見架構模式 | 能分辨固定流程與自主決策代理的適用情境 |
| **第 1 章** | [建立 LangChain 開發環境](./講義/建立langchain開發環境/README.md) | 使用 Miniconda、Docker 或 uv 建置 Python、LangChain 與本機模型環境 | 電腦可成功執行 Python 並匯入 LangChain 套件 |

### 階段 2：核心元件操作

| 章節 | 主題 | 說明 | 完成後會看到 |
| :--- | :--- | :--- | :--- |
| **第 2 章** | [Gradio 介面使用](https://github.com/roberthsu2003/gradio)（外部教材） | 使用 Gradio 快速建立互動式網頁 **圖形使用者介面（GUI）**（閱讀後請返回本頁繼續第 3 章） | 在瀏覽器開啟可輸入文字並即時回覆的網頁介面 |
| **第 3 章** | [本機端模型：連結 Ollama](./講義/0_連結ollama/README.md) | 在自己電腦部署 Ollama 並執行開源的大型語言模型 | 不需連網與付費 **應用程式介面（API）** 即可與模型對話 |
| **第 4 章** | [聊天模型（Chat Models）](./講義/1_chat_models/README.md) | 整合多種雲端與本機模型，管理對話紀錄與角色設定 | 透過統一的程式碼介面切換不同語言模型 |
| **第 5 章** | [提示樣板（Prompt Templates）](./講義/2_prompt_templates/README.md) | 學習 **提示工程（Prompt Engineering）** 與動態變數樣板 | 透過一份樣板自動套用不同輸入資料產生結構化提示 |

### 階段 3：進階串接應用

| 章節 | 主題 | 說明 | 完成後會看到 |
| :--- | :--- | :--- | :--- |
| **第 6 章** | [鏈（Chains）](./講義/3_chains/README.md) | 將提示樣板、模型與輸出解析器串接成自動化管線 | 單次呼叫即可完成多步驟資料轉換與文字處理 |
| **第 7 章** | [檢索增強生成（RAG）](./講義/4_rag/README.md) | 結合 **向量資料庫（Vector Database）**、文字分割與 **嵌入（Embedding）** 模型 | 讓模型依據你提供的 PDF 或網頁內容精準回答問題 |
| **第 8 章** | [代理與工具（Agents & Tools）](./講義/5_agents_and_tools/README.md) | 建立自訂 **工具（Tools）** 與多代理協作實戰（研究助手、客服系統） | 模型能自主決定何時呼叫外部工具查資料並完成任務 |

### 階段 4：實戰整合

| 章節 | 主題 | 說明 | 完成後會看到 |
| :--- | :--- | :--- | :--- |
| **第 9 章（選讀）** | [簡單應用範例](./講義/簡單範例/README.md) | 常見應用場景參考程式碼集（建置中，可依興趣選讀，或直接前往第 10 章） | 了解八種職場情境的 LangChain 整合寫法 |
| **第 10 章** | [實戰部署：LINE 與 Vercel](./講義/6_deployment/README.md) | 使用 FastAPI 部署 Python 後端，並串接 LINE 官方帳號與 Vercel 網頁前端 | 手機 LINE 與公開 Vercel 網址皆可實際對話 |

---

## 快速開始指南

- **零基礎初學者**：請依序從 [第 0 章 何謂 AI 代理](./講義/何謂AIAgent/README.md) 與 [第 1 章 建立開發環境](./講義/建立langchain開發環境/README.md) 開始，每章均附有可執行的範例程式與自我測驗。
- **已熟悉 Python 與 API 的開發者**：
  - 想讓模型讀取私有文件，請直接前往 [第 7 章 檢索增強生成（RAG）](./講義/4_rag/README.md)。
  - 想讓模型自動呼叫工具執行任務，請前往 [第 8 章 代理與工具](./講義/5_agents_and_tools/README.md) 查看實戰案例。

---

## 技術架構特色與學習資源

<details>
<summary>展開查看本課程使用的核心工具、部署選項與外部參考資源</summary>

### 核心技術與介面工具
- **模組化開發**：以 LangChain 元件為核心，可獨立測試後再組合成完整流程。
- **互動介面**：主要搭配 Gradio 快速建立網頁操作介面，亦相容 Streamlit 或其他前端框架。
- **彈性部署**：支援 Ollama 本機離線運行、雲端模型 API，以及混合架構。

### 參考資料與社群
- [LangChain 官方文件](https://python.langchain.com/)
- [LangChain Crash Course 教材庫](https://github.com/bhancockio/langchain-crash-course)
- [LangChain 基礎教學影片](https://youtu.be/yF9kGESAi3M?si=yfU54HMUf9yrm0kW)
- [AI 介面：Gradio 教學](https://github.com/roberthsu2003/gradio)
- [LangChain GitHub Issues](https://github.com/langchain-ai/langchain)
- [LangChain Discord 社群](https://discord.gg/langchain)

</details>
