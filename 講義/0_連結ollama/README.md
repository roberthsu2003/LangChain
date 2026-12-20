[課程總覽](../../README.md) › [第 1 章 建立開發環境](../建立langchain開發環境/README.md) › 第 3 章 本機端模型：連結 Ollama

**學習進度**：[第 1 章 建立開發環境](../建立langchain開發環境/README.md) ➔ **第 3 章 本機模型 Ollama** ➔ [第 4 章 聊天模型](../1_chat_models/README.md)

# 第 3 章 本機端模型：連結 Ollama

**本章導覽** ｜ [為什麼使用本機模型](#為什麼使用本機模型) ｜ [安裝 Ollama](#安裝-ollama) ｜ [連線架構說明](#連線架構說明) ｜ [使用 Python 呼叫 Ollama](#使用-python-呼叫-ollama) ｜ [使用 LangChain 呼叫 Ollama](#使用-langchain-呼叫-ollama) ｜ [自我檢核](#自我檢核)

## 為什麼使用本機模型

在公司處理內部合約、財務報表或客戶名單時，往往不希望把敏感資料上傳到外部雲端伺服器。透過 Ollama，我們可以在自己的電腦上部署並執行開源的 **大型語言模型（LLM）**，也就是所謂的 **本機模型（Local LLM）**。

使用本機模型的三個優點：

- **資料隱私**：所有對話與文件都在自己的電腦運算，不會離開公司內網。
- **零呼叫費用**：不需要申請付費的 **應用程式介面（API）** 金鑰，適合反覆測試與練習。
- **離線可用**：沒有網際網路的環境一樣能與模型互動。

---

## 安裝 Ollama

請依你的開發環境選擇對應的安裝方式：

### 方式一：本機直接安裝（推薦）

1. 前往 [Ollama 官方網站](https://ollama.com/) 下載並安裝對應作業系統的安裝檔。
2. 安裝完成後開啟終端機，下載並執行模型（以 Meta 的 `llama3.2` 為例）：

```bash
ollama run llama3.2
```

3. 更多 **命令列介面（CLI）** 指令可參考 [Ollama 官方 CLI 說明](https://github.com/ollama/ollama/blob/main/README.md)。

### 方式二：在 Docker 容器內安裝 Ollama（純處理器 CPU 模式）

如果希望將 Ollama 服務本身也隔離在 **容器（Container）** 內，可參考 [Ollama Docker 官方說明](https://hub.docker.com/r/ollama/ollama)：

1. 啟動 Ollama 容器並將服務連接埠 `11434` 對應出來：

```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

2. 進入容器下載並執行模型（例如 `llama3:3b`）：

```bash
docker exec -it ollama ollama run llama3:3b
```

<details>
<summary>補充：若使用 Dev Container，需在 devcontainer.json 加入網路設定</summary>

若你的程式在 **開發環境容器（Dev Container）** 執行，可在 `devcontainer.json` 加入以下參數以共用主機網路：

```json
// 使用 --network=host，代表直接使用主機的網路
"runArgs": ["--network=host", "--name", "python_langchain"]
```

</details>

---

## 連線架構說明

初次使用最常遇到「連不到 Ollama」的錯誤，原因通常是 Python 程式與 Ollama 所在的環境位置不同。請對照下圖選擇正確的連線網址：

![Python 在本機與 Docker 容器內連線至 Ollama 伺服器的架構對比圖](./images/ollama-connection-modes.svg)

- **Python 與 Ollama 都在本機**：使用預設網址 `http://localhost:11434`（不需特別指定 `host`）。
- **Python 在 Docker 容器內，Ollama 在主機**：必須改用 `http://host.docker.internal:11434`。

[↑ 回到本章導覽](#第-3-章-本機端模型連結-ollama)

---

## 使用 Python 呼叫 Ollama

### 1. 安裝官方 Python 套件

在你的虛擬環境中安裝 `ollama` 套件：

```bash
pip install ollama
```

官方套件文件可參考 [ollama-python GitHub](https://github.com/ollama/ollama-python)。

### 2. 本機直接呼叫範例

當 Python 與 Ollama 都在同一台電腦執行時，直接匯入 `chat` 即可對話：

```python
from ollama import chat, ChatResponse

response: ChatResponse = chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Why is the sky blue?",
        },
    ],
)
print(response.message.content)
```

### 3. Docker 容器內呼叫主機 Ollama 範例

當 Python 執行於容器內時，需建立 `Client` 並將 `host` 指向 `http://host.docker.internal:11434`：

```python
from ollama import Client

client = Client(
    host="http://host.docker.internal:11434",
    headers={"x-some-header": "some-value"},
)

response = client.chat(
    model="gpt-oss:20b",
    messages=[
        {
            "role": "user",
            "content": "Why is the sky blue?",
        },
    ],
)
print(response["message"]["content"])
```

<details>
<summary>進階補充：直接使用 Ollama REST API（含生成模式與串流聊天模式範例）</summary>

如果想了解底層 HTTP 請求如何運作，可參考 [Ollama REST API 官方文件](https://github.com/ollama/ollama/blob/main/docs/api.md) 與本章的筆記本範例。透過 **表徵狀態傳輸應用程式介面（REST API）** 可以自行控制 **串流（Streaming）** 輸出與 **JSON（JavaScript Object Notation）** 回傳格式：

- **生成模式（非串流，一次取得完整回應）**：[lesson1.ipynb](./lesson1.ipynb)
- **聊天模式（串流模式，打字機逐字輸出）**：[lesson2.ipynb](./lesson2.ipynb)

```python
# 節錄自 lesson2.ipynb：以串流模式呼叫 /api/chat
import json
import requests

def chat_with_ollama(prompt: str):
    url = "http://host.docker.internal:11434/api/chat"
    payload = {
        "model": "llama3.2:latest",
        "messages": [{"role": "user", "content": prompt}],
        "stream": True,
    }
    response = requests.post(url, json=payload, stream=True)
    response.raise_for_status()
    for line in response.iter_lines():
        if line:
            chunk = json.loads(line.decode("utf-8"))
            if "message" in chunk and "content" in chunk["message"]:
                print(chunk["message"]["content"], end="", flush=True)
            if chunk.get("done", False):
                print()
                break
```

</details>

[↑ 回到本章導覽](#第-3-章-本機端模型連結-ollama)

---

## 使用 LangChain 呼叫 Ollama

在實務專案中，我們通常會透過 LangChain 的 `langchain_ollama` 套件來呼叫本機模型。這樣做的好處是程式碼寫法與雲端模型完全一致，未來要切換成雲端模型時幾乎不用重寫邏輯。

完整範例請開啟 [lesson3.ipynb](./lesson3.ipynb)：

```python
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from IPython.display import display, Markdown

# 1. 定義提示樣板（Prompt Template）
template = """問題:{question}
輸出格式:請使用markdown語法回答
輸出語言:繁體中文(正體中文)
"""

# 2. 建立提示樣板與本機模型物件
prompt = ChatPromptTemplate.from_template(template)
llm = OllamaLLM(model="llama3.2:latest")

# 3. 使用管道運算子 | 串接成鏈（Chain）
chain = prompt | llm

# 4. 傳入問題並顯示 Markdown 格式的結果
question = "天空為什麼是藍色的？"
result = chain.invoke({"question": question})
display(Markdown(str(result)))
```

### 讀懂這段程式

- **輸入資料**：變數 `question` 儲存要詢問的問題，透過 `chain.invoke({"question": question})` 傳入。
- **處理過程**：`|` 是 LangChain 提供的管道運算子，會自動把 `prompt` 填入問題後的文字，交給 `llm`（`llama3.2:latest`）推論。
- **修改方向**：如果想換用其他已下載的本機模型，只需修改 `OllamaLLM(model="模型名稱")` 即可。

[↑ 回到本章導覽](#第-3-章-本機端模型連結-ollama)

---

## 自我檢核

完成本章實作後，請確認你已達成以下項目：

1. 在終端機執行 `ollama list`，能看到已下載的模型名稱（例如 `llama3.2:latest`）。
2. 執行 [lesson3.ipynb](./lesson3.ipynb) 後，畫面能以繁體中文印出「天空為什麼是藍色的？」的 Markdown 解答。
3. 嘗試修改程式中的 `question` 變數（例如改成職場問題「請寫一封請假信範例」），能獲得對應的新回答。

---

[⬅️ 上一章：第 1 章 建立開發環境](../建立langchain開發環境/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 4 章 聊天模型 ➔](../1_chat_models/README.md)
