[課程總覽](../../README.md) › [第 3 章 本機模型 Ollama](../0_連結ollama/README.md) › 第 4 章 聊天模型（Chat Models）

**學習進度**：[第 3 章 本機模型 Ollama](../0_連結ollama/README.md) ➔ **第 4 章 聊天模型** ➔ [第 5 章 提示樣板](../2_prompt_templates/README.md)

# 第 4 章 聊天模型（Chat Models）

**本章導覽** ｜ [模型與金鑰設定](#模型與金鑰設定) ｜ [連結各家模型基本範例](#連結各家模型基本範例) ｜ [整合 Gradio 互動介面](#整合-gradio-互動介面) ｜ [對話管理與記憶歷史紀錄](#對話管理與記憶歷史紀錄) ｜ [多模型回應比較](#多模型回應比較) ｜ [儲存歷史訊息至雲端資料庫](#儲存歷史訊息至雲端資料庫) ｜ [自我檢核](#自我檢核)

## 為什麼需要聊天模型介面

在職場上開發智慧客服或內部問答機器人時，常會遇到一個現實問題：測試階段用免費的本機模型，上線時想換成雲端模型以獲得更高的準確度，難道整份程式都要重寫嗎？

LangChain 的 **聊天模型（Chat Models）** 提供統一的呼叫介面。不論底層用的是 Google Gemini、OpenAI GPT 還是本機的 Ollama，你都可以用幾乎相同的程式碼呼叫模型、傳遞對話歷史紀錄，並在需要時輕鬆切換模型。

---

## 模型與金鑰設定

### 1. 安裝對應的模型整合套件

在專案根目錄執行以下指令，安裝課程鎖定的套件版本：

```bash
uv sync
```

若使用 Conda 或 pip，請先啟用虛擬環境，再於專案根目錄執行 `pip install -r requirements.txt`。

> 請勿單獨執行 `pip install langchain`。課程範例採用 LangChain 0.3 寫法，未指定版本會裝到 1.x，執行時會出現 `ModuleNotFoundError`。

### 2. 申請應用程式介面（API）金鑰

- **Google Gemini（提供免費額度試用）**：前往 [Google AI Studio](https://aistudio.google.com/) 取得金鑰。
- **OpenAI（需付費儲值）**：前往 [OpenAI Platform](https://platform.openai.com/docs/overview)，點選右上角設定後，於左側選單選取 API keys 建立金鑰。
- **Ollama（本機執行，無須金鑰）**：請先完成 [第 3 章 本機模型 Ollama](../0_連結ollama/README.md) 的安裝。

### 3. 在 `.env` 檔案設定環境變數

在專案根目錄的 `.env` 檔案中填入你的金鑰（切勿將 `.env` 上傳至公開的 GitHub 儲存庫）：

```env
GOOGLE_API_KEY=你的Google金鑰
OPENAI_API_KEY=你的OpenAI金鑰
```

[↑ 回到本章導覽](#第-4-章-聊天模型chat-models)

---

## 連結各家模型基本範例

完整範例請開啟 [1chat_model_basic.ipynb](./1chat_model_basic.ipynb)。你可以觀察到，三種不同來源的模型都統一使用 `.invoke()` 呼叫並透過 `.content` 取得文字結果：

### Google Gemini

```python
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()  # 讀取 .env 中的 GOOGLE_API_KEY

model = ChatGoogleGenerativeAI(model="gemini-flash-latest")
result = model.invoke("81除以9的答案是?")
print(result.content)
```

### OpenAI GPT

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()  # 讀取 .env 中的 OPENAI_API_KEY

model = ChatOpenAI(model="gpt-5-mini")
result = model.invoke("81除以9的答案是?")
print(result.content)
```

### Ollama 本機模型

```python
from langchain_ollama import ChatOllama

# 若 Python 在本機執行，請改為 http://localhost:11434
model = ChatOllama(model="llama3.2:latest", base_url="http://host.docker.internal:11434")
result = model.invoke("81除以9的答案是?")
print(result.content)
```

> **常見問題排除**：若出現 `AuthenticationError` 或金鑰無效錯誤，請檢查 `.env` 是否放在正確的專案根目錄，以及變數名稱是否拼寫正確。

---

## 整合 Gradio 互動介面

將聊天模型包成網頁介面後，非技術背景的同事也能直接在瀏覽器中測試模型效果。範例程式位於 [1ollama_gradio.py](./1ollama_gradio.py)：

```python
from langchain_ollama import ChatOllama
import gradio as gr
from dotenv import load_dotenv
import os

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2:latest")

model = ChatOllama(model=MODEL_NAME, base_url=OLLAMA_URL)

def answer(prompt: str) -> str:
    """將使用者輸入送給模型並回傳文字結果。"""
    if not prompt:
        return ""
    res = model.invoke(prompt)
    return res.content if hasattr(res, "content") else str(res)

iface = gr.Interface(
    fn=answer,
    inputs=gr.Textbox(lines=3, placeholder="在此輸入問題，按送出..."),
    outputs="text",
    title="Ollama 簡易 Gradio 範例",
    description="示範如何將 Ollama 聊天模型整合到 Gradio 網頁介面。",
)

if __name__ == "__main__":
    iface.launch(server_name="0.0.0.0", server_port=7860)
```

![Ollama 整合 Gradio 網頁介面執行畫面](./images/pic1.png)

> **進階實作**：如果想體驗支援多模型切換與對話紀錄的完整 Gradio 應用程式，請參閱 [Gradio 聊天應用程式使用說明](./chat_models_app/GRADIO_應用程式使用說明.md)。

[↑ 回到本章導覽](#第-4-章-聊天模型chat-models)

---

## 對話管理與記憶歷史紀錄

### 為什麼模型需要訊息列表

語言模型本身沒有記憶能力，每次呼叫 `model.invoke()` 都是一次獨立的請求。為了讓模型記住上下文（例如客服機器人必須記得使用者剛才提供的訂單編號），我們必須將三種角色訊息放進 `messages` 列表中一併送出：

- **`SystemMessage`（系統訊息）**：設定 AI 的角色定位與回答規則（例如「你是一位親切的客服專員」）。
- **`HumanMessage`（使用者訊息）**：使用者每次輸入的問題。
- **`AIMessage`（模型回應訊息）**：模型先前產生的回答，保留在列表中作為後續對話的上下文。

![聊天模型無記憶單次呼叫與使用 chat_history 列表保存上下文的比較圖](./images/chat-history-flow.svg)

### 實作練習檔案

1. **基礎對話管理（單輪設定系統角色與歷史訊息）**：
   - [2.簡單的對話管理_gpt-4o.ipynb](./2.簡單的對話管理_gpt-4o.ipynb)
   - [2.簡單的對話管理_gemini.ipynb](./2.簡單的對話管理_gemini.ipynb)
   - [2.簡單的對話管理_ollama.ipynb](./2.簡單的對話管理_ollama.ipynb)
2. **了解對話管理的實用性（比較有無歷史紀錄的回答差異）**：
   - [2.對話管理的實用性_gpt-4o.py](./2.對話管理的實用性_gpt-4o.py)
   - [2.對話管理的實用性_gemini.py](./2.對話管理的實用性_gemini.py)
   - [2.對話管理的實用性_ollama.py](./2.對話管理的實用性_ollama.py)
   - [對話管理的實用性輸出結果整理](./對話管理的實用性_輸出結果.md)
3. **持續對話迴圈（透過 `while` 迴圈累積 `chat_history`，輸入 `exit` 結束）**：
   - [4.記憶對話記錄_ollama.ipynb](./4.記憶對話記錄_ollama.ipynb)
   - [4.記憶對話記錄_gemini.ipynb](./4.記憶對話記錄_gemini.ipynb)

[↑ 回到本章導覽](#第-4-章-聊天模型chat-models)

---

## 多模型回應比較

在導入公司系統前，常需要比較不同模型在相同提示詞下的品質與速度。開啟 [3.多模型回應和比較_gemini_ollama.ipynb](./3.多模型回應和比較_gemini_ollama.ipynb)，即可同時向 Gemini 與 Ollama 發送相同問題並並列比較回答內容。

---

## 儲存歷史訊息至雲端資料庫

如果只是將對話存在 Python 列表（List）中，程式關閉後對話紀錄就會消失。在真實的客服或助理系統中，我們可以將歷史訊息儲存到雲端的 **資料庫（Database）**（本範例使用 Firebase Firestore），讓使用者下次登入時能接續之前的對話。

完整範例請開啟 [5.儲存歷史訊息至Firebase_Firestore.ipynb](./5.儲存歷史訊息至Firebase_Firestore.ipynb)。

<details>
<summary>展開查看 Firebase Firestore 申請與 Google Cloud CLI 認證步驟</summary>

1. 建立 Firebase 帳號並新增一個 **專案（Project）**，記下你的專案 ID（Project ID）。
2. 在 Firebase 專案中啟用 **Firestore Database**。
3. 在電腦安裝 Google Cloud **命令列介面（CLI）**（參考 [官方安裝指南](https://cloud.google.com/sdk/docs/install)）：
   - macOS：`brew install google-cloud-cli`
   - Windows：`choco install google-cloud-sdk`
4. 執行 **應用程式預設憑證（ADC，Application Default Credentials）** 登入認證：
   ```bash
   gcloud auth application-default login
   ```
5. 設定預設專案並啟用 Firestore API：
   ```bash
   gcloud config set project <你的專案ID>
   ```
6. 確認已在專案根目錄安裝課程套件（已包含 Firestore 所需套件）：
   ```bash
   uv sync
   ```

</details>

---

## 自我檢核

完成本章後，請確認你能完成以下任務：

1. 成功執行 [1chat_model_basic.ipynb](./1chat_model_basic.ipynb) 中的任一模型，並印出 `81除以9` 的正確答案 `9`。
2. 執行 [4.記憶對話記錄_ollama.ipynb](./4.記憶對話記錄_ollama.ipynb) 或 Gemini 版本，先告訴 AI「我負責採購部門」，再問「我負責哪個部門？」，確認 AI 能正確回答「採購部門」。
3. 成功啟動 [1ollama_gradio.py](./1ollama_gradio.py) 並在瀏覽器中完成一次提問。

---

[⬅️ 上一章：第 3 章 本機模型 Ollama](../0_連結ollama/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 5 章 提示樣板 ➔](../2_prompt_templates/README.md)
