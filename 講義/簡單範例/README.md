[課程總覽](../../README.md) › [第 8 章 代理與工具](../5_agents_and_tools/README.md) › 第 9 章 簡單應用範例

**學習進度**：[第 8 章 代理與工具](../5_agents_and_tools/README.md) ➔ **第 9 章 簡單應用範例** ➔ [第 10 章 實戰部署](../6_deployment/README.md)

# 第 9 章 簡單應用範例（選讀／建置中）

> **自學提醒**：本章目前為「參考程式碼選集」，部分範例使用 OpenAI API。您可依需求挑選感興趣的情境參考，或直接前往 [第 10 章 實戰部署](../6_deployment/README.md) 完成 LINE 與網頁部署。

**本章導覽** ｜ [範例應用總覽](#範例應用總覽) ｜ [快速實作參考程式碼](#快速實作參考程式碼) ｜ [自我檢核](#自我檢核)

## 範例應用總覽

LangChain 是一個用來開發 **大型語言模型（LLM）** 應用的開源框架。本章整理八種常見的職場與生活應用場景，幫助你把前面章節學到的 **提示樣板（Prompt Template）**、**記憶（Memory）**、**檢索增強生成（RAG）** 與 **代理（Agent）** 整合到實際情境中：

| 編號 | 應用名稱 | 職場／生活場景 | 使用的核心技術 |
| :--- | :--- | :--- | :--- |
| **1** | **語言翻譯助手** | 多語言客服訊息即時翻譯 | `ChatModel` ＋ `SystemMessage` |
| **2** | **文件問答系統** | 企業內部 PDF 手冊與規章查詢 | 文件載入 ＋ **向量資料庫（Vector Database）** ＋ RAG |
| **3** | **記憶型聊天機器人** | 記住對話上下文的個人助理 | 對話歷史紀錄（Memory） |
| **4** | **長文摘要工具** | 會議記錄、論文或長篇文章重點整理 | 文字分割 ＋ 摘要鏈 |
| **5** | **即時搜尋代理** | 查詢即時天氣、新聞與網路資訊 | `Agent` ＋ 外部搜尋 **應用程式介面（API）** |
| **6** | **餐廳點餐助手** | 依據菜單文字回答顧客素食或價格問題 | `TextLoader` ＋ RAG 檢索 |
| **7** | **旅遊行程規劃** | 依旅遊天數與偏好動態產生行程建議 | `PromptTemplate` 動態變數 |
| **8** | **程式碼審查助手** | 讀取程式碼檔案並提出改善建議 | 文字分割 ＋ LLM 審查提示 |

---

## 快速實作參考程式碼

以下精選兩個最常用的職場情境作為參考起點，其餘範例可展開下方清單檢視。

### 範例 1：簡單的語言翻譯應用

```python
import getpass
import os
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage

if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter OpenAI API key: ")

model = init_chat_model("gpt-4o-mini", model_provider="openai")

messages = [
    SystemMessage(content="將以下英文翻譯成自然的繁體中文"),
    HumanMessage(content="Hello, how are you today?"),
]

response = model.invoke(messages)
print(response.content)
```

### 範例 2：旅遊行程規劃（動態變數樣板）

```python
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = PromptTemplate(
    input_variables=["destination", "days", "interests"],
    template="為計畫在 {destination} 旅行 {days} 天的旅客設計行程，重點關注 {interests}。",
)

formatted_prompt = prompt.format(
    destination="京都",
    days="3",
    interests="文化遺產與美食",
)

response = llm.invoke(formatted_prompt)
print(response.content)
```

<details>
<summary>展開查看其餘六個應用場景（文件問答、記憶對話、長文摘要、搜尋代理、點餐助手、程式審查）參考寫法</summary>

### 3. 具有記憶功能的聊天機器人
```python
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")
conversation = ConversationChain(llm=llm, memory=ConversationBufferMemory())
print(conversation.run("你好，我的名字是小明。"))
print(conversation.run("我剛剛說了什麼？"))
```

### 4. 文件問答系統（RAG）與餐廳點餐助手
```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

documents = PyPDFLoader("example.pdf").load()
vector_store = FAISS.from_documents(documents, OpenAIEmbeddings())
qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(model="gpt-4o-mini"),
    chain_type="stuff",
    retriever=vector_store.as_retriever(),
)
print(qa_chain.run("文件中提到什麼關於 AI 的內容？"))
```
> 若將 `PyPDFLoader("example.pdf")` 換成 `TextLoader("menu.txt")`，即可做成餐廳菜單點餐助手。

### 5. 文字摘要生成
```python
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI

docs = WebBaseLoader("https://example.com/article").load()
split_docs = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
chain = load_summarize_chain(ChatOpenAI(model="gpt-4o-mini"), chain_type="map_reduce")
print(chain.run(split_docs))
```

### 6. 程式碼審查助手
```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import ChatOpenAI

documents = TextLoader("code.py").load()
split_docs = CharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(documents)
llm = ChatOpenAI(model="gpt-4o-mini")
response = llm.invoke(f"審查以下程式碼並提供改進建議：\n{split_docs[0].page_content}")
print(response.content)
```

- 更多官方教學範例可參考 [LangChain 官方教學文件](https://python.langchain.com/docs/tutorials/)。

</details>

[↑ 回到本章導覽](#第-9-章-簡單應用範例建置中)

---

## 自我檢核

1. 根據你的工作需求，從上方表格挑出一個最貼近的應用場景。
2. 嘗試修改範例中的提示詞或資料來源（例如把旅遊地點改成「台北」、或把翻譯語言改成「日文」），確認能成功執行並獲得預期結果。

---

[⬅️ 上一章：第 8 章 代理與工具](../5_agents_and_tools/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 10 章 實戰部署 ➔](../6_deployment/README.md)
