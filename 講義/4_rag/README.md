[課程總覽](../../README.md) › [第 6 章 鏈（Chains）](../3_chains/README.md) › 第 7 章 檢索增強生成（RAG）

**學習進度**：[第 6 章 鏈（Chains）](../3_chains/README.md) ➔ **第 7 章 檢索增強生成（RAG）** ➔ [第 8 章 代理與工具](../5_agents_and_tools/README.md)

# 第 7 章 檢索增強生成（RAG）

**本章導覽** ｜ [什麼是 RAG](#什麼是-rag) ｜ [兩階段運作流程圖解](#兩階段運作流程圖解) ｜ [教學範例一覽](#教學範例一覽) ｜ [實戰案例與測驗](#實戰案例與測驗) ｜ [快速動手試試](#快速動手試試) ｜ [繁體中文嵌入模型選型](#繁體中文嵌入模型選型) ｜ [自我檢核](#自我檢核)

## 什麼是 RAG

在公司導入 AI 問答時，直接問 **大型語言模型（LLM）**「本公司的報帳規定是什麼？」或「這台冷氣機的濾網怎麼拆洗？」，模型往往會回答不知道，甚至自己編造看似合理的錯誤答案。

**檢索增強生成（RAG，Retrieval-Augmented Generation）** 是一種結合「外部知識庫檢索」與「模型生成」的技術，讓模型先從你提供的手冊或合約中找到相關段落，再根據實際文字內容回答問題：

- **知識隨時可更新**：只要更新資料夾中的文件並重新建立索引，無須重新訓練模型。
- **回答有憑有據**：可追溯來源檔案與段落，大幅降低 AI 編造內容的風險。
- **導入成本低**：相較於模型 **微調（Fine-tuning）**，建立知識庫更經濟且易於維護。

> **先備觀念**：開始實作前，建議先閱讀 [了解向量資料庫與嵌入模型](./向量資料庫與嵌入模型.md)。

---

## 兩階段運作流程圖解

![檢索增強生成（RAG）準備知識庫與線上問答檢索兩階段流程圖](./images/rag-workflow.svg)

---

## 教學範例一覽

### 互動式筆記本教學（Jupyter Notebook）

本章使用 `books/` 目錄下的真實繁體中文手冊（家電、交通、信用卡、租屋契約等）作為練習資料：

| 單元 | 主題 | 核心內容 | 檔案 | 完成後能學會 |
| :--- | :--- | :--- | :--- | :--- |
| **1. RAG 基礎入門** | 建立與查詢 | 建立向量資料庫並進行相似搜尋 | [1_rag_basics.ipynb](./1_rag_basics.ipynb) | 理解 **向量資料庫（Vector Database）** 的建立與檢索 |
| **2. 多檔案與中繼資料** | **中繼資料（Metadata）** | 標記文件來源檔案並過濾查詢 | [2_rag_basics_metadata.ipynb](./2_rag_basics_metadata.ipynb) | 處理多個檔案並追蹤回答來源 |
| **3. 文字分割策略** | 分割比較 | 比較 5 種文字分割器的切分效果 | [3_text_splitting.ipynb](./3_text_splitting.ipynb) | 理解 `chunk_size` 與重疊對檢索準確度的影響 |
| **4. 嵌入模型比較** | 模型評測 | 比較 4 種 **嵌入模型（Embedding Model）** | [4_embedding_comparison.ipynb](./4_embedding_comparison.ipynb) | 針對繁體中文挑選合適的模型 |
| **5. 檢索器策略** | 進階檢索 | 比較 Similarity、MMR 與門檻過濾 | [5_retriever_strategies.ipynb](./5_retriever_strategies.ipynb) | 調整檢索參數提升命中率 |
| **6. 單次問答系統** | 完整問答鏈 | 結合檢索器與 RAG 鏈回答問題 | [6_one_off_question.ipynb](./6_one_off_question.ipynb) | 建立可運作的知識庫問答系統 |
| **7. 對話式 RAG** | 多輪對話 | 結合對話歷史進行追問 | [7_conversational_rag.ipynb](./7_conversational_rag.ipynb) | 實作能記住上下文的多輪問答機器人 |
| **8. 網頁內容 RAG** | 網頁載入 | 使用 `WebBaseLoader` 抓取網頁內容 | [8_web_scraping.ipynb](./8_web_scraping.ipynb) | 將線上網頁知識整合進 RAG 系統 |

- **進階網頁爬取範例（選修）**：[8_rag_web_scrape_firecrawl.py](./8_rag_web_scrape_firecrawl.py) 示範如何透過 Firecrawl **應用程式介面（API）** 處理需要 JavaScript 渲染的動態網頁。

[↑ 回到本章導覽](#第-7-章-檢索增強生成rag)

---

## 實戰案例與測驗

### Gradio 互動實戰案例

| 案例 | 核心技術 | 檔案 | 職場應用場景 |
| :--- | :--- | :--- | :--- |
| **案例 1：智慧文件問答系統** | Chroma ＋ RAG 鏈 ＋ 中繼資料過濾 | [case1_smart_document_qa_system.py](./case1_smart_document_qa_system.py) | 企業知識庫、客服手冊查詢 |
| **案例 2：多文件智慧比較系統** | 並行檢索 ＋ `RunnableParallel` ＋ RAG | [case2_document_comparison_system.py](./case2_document_comparison_system.py) | 產品規格比較、合約條文對照 |

操作前可先閱讀 [RAG 實戰案例使用說明](./RAG_實戰案例使用說明.md)，並依下列指令啟動（請先啟用你的虛擬環境，例如 `source .venv/bin/activate` 或 `.venv\Scripts\activate`）：

```bash
cd 4_rag
python case1_smart_document_qa_system.py   # 案例 1（瀏覽器開啟 7860 連接埠）
python case2_document_comparison_system.py # 案例 2（瀏覽器開啟 7861 連接埠）
```

### 章節測驗

- 完成實作後，可挑戰 [RAG 章節測驗（10 題選擇題）](./quiz_rag.md)，檢驗自己對 Chroma、文字分割、中繼資料過濾與檢索策略的掌握度。

---

## 快速動手試試

### 1. 安裝必要套件

在專案根目錄執行以下指令，安裝課程鎖定的套件版本：

```bash
uv sync
```

若使用 Conda 或 pip，請先啟用虛擬環境，再於專案根目錄執行 `pip install -r requirements.txt`。

> 請勿單獨執行 `pip install langchain`。課程範例採用 LangChain 0.3 寫法，未指定版本會裝到 1.x，執行時會出現 `ModuleNotFoundError`。

### 2. 建立第一個 RAG 問答基礎流程

```python
import os
from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# 1. 載入文件（範例位於 books/ 目錄）
loader = TextLoader("books/智慧型手機使用手冊.txt")
documents = loader.load()

# 2. 分割文字：每段最多 500 字元（避免超過嵌入模型上限），段落間重疊 100 字元避免上下文斷裂
text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = text_splitter.split_documents(documents)

# 3. 載入支援中文的嵌入模型
embeddings = HuggingFaceEmbeddings(model_name="intfloat/multilingual-e5-small")

# 4. 建立或載入持久化向量資料庫
db_path = os.path.abspath("./db/mobile")
if Path(db_path).exists():
    db = Chroma(persist_directory=db_path, embedding_function=embeddings)
else:
    db = Chroma.from_documents(docs, embeddings, persist_directory=db_path)

# 5. 檢索與「相機功能」最相似的 3 個段落
results = db.similarity_search("相機功能", k=3)
print(results)
```

#### 讀懂這段程式

- **避免重複建立資料庫**：透過 `Path(db_path).exists()` 檢查本機是否已存有 Chroma 資料庫；若已存在就直接載入，省下重新計算嵌入向量的時間。
- **段落長度**：`multilingual-e5-small` 一次最多讀取 512 tokens，超過的文字不會納入搜尋。本章手冊每段 500 字約為 280 tokens，1000 字則多半會超過上限。
- **核心四元件**：文件載入器（`TextLoader`）→ 文字分割器（`CharacterTextSplitter`）→ 嵌入模型（`HuggingFaceEmbeddings`）→ 向量資料庫（`Chroma`）。

[↑ 回到本章導覽](#第-7-章-檢索增強生成rag)

---

## 繁體中文嵌入模型選型

處理繁體中文與中英混合文件時，可依硬體資源與準確度需求選擇以下三款開源模型：

| 模型名稱 | 最大長度 | 參數量 | 向量維度 | 適用建議 |
| :--- | :--- | :--- | :--- | :--- |
| `BAAI/bge-m3` | 8192 tokens | 約 569M | 1024 | **追求最高準確度首選**：支援百種語言與長文件，支援 **稠密檢索（Dense Retrieval）** 與 **稀疏檢索（Sparse Retrieval）** |
| `intfloat/multilingual-e5-small` | 512 tokens | 約 118M | 384 | **一般電腦首選，本課程採用**：體積小、速度快，中文每段建議約 500 字 |
| `intfloat/multilingual-e5-large` | 512 tokens | 約 560M | 1024 | **硬體充足時可比較**：下載約 2.3 GB，本章手冊的測試結果與小型版接近 |

> **曾用舊版教材執行過本章嗎？** 課程已將嵌入模型由 `jinaai/jina-embeddings-v2-base-zh` 換成 `intfloat/multilingual-e5-small`。新版套件無法直接載入舊模型，兩者的向量維度也不同，舊資料庫不能沿用。若出現 `dimension of 768, got 384` 錯誤，請刪除 `講義/4_rag/db/` 資料夾，再從 [1_rag_basics.ipynb](./1_rag_basics.ipynb) 開始重新執行。

<details>
<summary>展開查看模型實測細節與 SentenceTransformer 單獨測試程式碼</summary>

- 若硬體記憶體充足且重視混合語言精準度，建議優先選用 `BAAI/bge-m3`。
- 若希望在本機電腦快速跑通範例、減少記憶體佔用，建議選用 `intfloat/multilingual-e5-small`。

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-small")
print(model.max_seq_length)  # 512，超過的文字會被截斷
embeddings = model.encode(["這是一段繁體中文測試", "This is an English test"])
```

- **官方參考資源**：[LangChain RAG 官方文件](https://python.langchain.com/docs/use_cases/question_answering/)、[Chroma 官方文件](https://docs.trychroma.com/)、[HuggingFace 嵌入模型列表](https://huggingface.co/models?pipeline_tag=sentence-similarity)。

</details>

---

## 自我檢核

1. 成功執行 [1_rag_basics.ipynb](./1_rag_basics.ipynb)，確認程式能在 `db/` 目錄建立向量資料庫並回傳查詢結果。
2. 執行 [6_one_off_question.ipynb](./6_one_off_question.ipynb) 與 [7_conversational_rag.ipynb](./7_conversational_rag.ipynb)，確認模型能依據手冊內容回答問題並支援連續追問。
3. 啟動 [case1_smart_document_qa_system.py](./case1_smart_document_qa_system.py) 在瀏覽器開啟 Gradio 介面，選擇任一本手冊提問並核對答案來源。
4. 完成 [RAG 章節測驗](./quiz_rag.md) 的 10 道題目。

---

[⬅️ 上一章：第 6 章 鏈（Chains）](../3_chains/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 8 章 代理與工具 ➔](../5_agents_and_tools/README.md)
