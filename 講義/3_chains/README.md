[課程總覽](../../README.md) › [第 5 章 提示樣板](../2_prompt_templates/README.md) › 第 6 章 鏈（Chains）

**學習進度**：[第 5 章 提示樣板](../2_prompt_templates/README.md) ➔ **第 6 章 鏈（Chains）** ➔ [第 7 章 檢索增強生成（RAG）](../4_rag/README.md)

# 第 6 章 鏈（Chains）

**本章導覽** ｜ [什麼是鏈（Chain）](#什麼是鏈chain) ｜ [LCEL 管線運作圖解](#lcel-管線運作圖解) ｜ [十種 Chain 學習地圖](#十種-chain-學習地圖) ｜ [快速動手試試](#快速動手試試) ｜ [常見問題與實戰案例](#常見問題與實戰案例) ｜ [自我檢核](#自我檢核)

## 什麼是鏈（Chain）

在日常工作中，我們很少只請 AI 回答一個問題就結束。更多時候，任務像是一條自動化生產線：收到客戶來信 → 套用提示樣板格式化 → 交給 **大型語言模型（LLM）** 分類或擬稿 → 解析輸出文字 → 產生最終報告。

**鏈（Chain）** 是 LangChain 的核心架構，用來將 **提示樣板（Prompt Templates）**、語言模型與資料處理函式串接成自動化工作流程，具備四項優勢：

- **模組化**：把複雜任務拆成可重複使用的小元件。
- **自動化**：組合一次之後，只要呼叫一次就能自動走完整條流程。
- **好維護**：每個環節職責明確，方便單獨替換模型或調整提示詞。
- **高彈性**：支援順序執行、同時多路平行運算與條件分支。

> **必修觀念**：開始實作前，建議先閱讀 [學習 Chain 前的必修基本觀念](./學習Chain前的必修基本觀念.md)，掌握 LangChain 運算語法基礎。

---

## LCEL 管線運作圖解

LangChain 使用 **LangChain 表達式語言（LCEL，LangChain Expression Language）** 的管道運算子 `|`，將左邊元件的輸出自動傳遞給右邊元件作為輸入：

![LangChain 鏈與 LCEL 管道運算子順序、並行與分支運作示意圖](./images/lcel-chain-pipeline.svg)

---

## 十種 Chain 學習地圖

本章依由淺至深的順序提供十種實作模式，每種皆附帶 Ollama 本機模型與 Gemini 雲端模型兩個版本：

| 類型 | 核心技術 | 範例檔案 | 主要職場用途 |
| :--- | :--- | :--- | :--- |
| **1. 基礎鏈** | **LCEL** 管道語法 | [Ollama](./1_chains_basics_ollama.ipynb) \| [Gemini](./1_chains_basics_gemini.ipynb) | 入門學習、單步驟問答與摘要 |
| **2. 擴展鏈** | `RunnableLambda` | [Ollama](./2_chains_extended_ollama.ipynb) \| [Gemini](./2_chains_extended_gemini.ipynb) | 加入自訂 Python 資料清理或格式轉換函式 |
| **3. 並行鏈** | `RunnableParallel` | [Ollama](./3_chains_parallel_ollama.ipynb) \| [Gemini](./3_chains_parallel_gemini.ipynb) | 同時執行多項分析（例如同步分析產品優缺點） |
| **4. 分支鏈** | `RunnableBranch` | [Ollama](./4_chains_branching_ollama.ipynb) \| [Gemini](./4_chains_branching_gemini.ipynb) | 依條件動態選擇處理路徑（例如正負評分流回覆） |
| **5. 串聯模型鏈** | 多模型順序呼叫 | [Ollama](./5_chains_sequential_model_ollama.ipynb) \| [Gemini](./5_chains_sequential_model_gemini.ipynb) | 前一個模型的輸出交由下一個模型翻譯或潤飾 |
| **6. 內部運作原理** | `RunnableSequence` | [Ollama](./6_chains_under_the_hood_ollama.ipynb) \| [Gemini](./6_chains_under_the_hood_gemini.ipynb) | 理解管道運算子背後的底層物件運作方式 |
| **7. 閉包模型鏈** | Lambda 閉包呼叫 | [Ollama](./7_chains_closure_model_ollama.ipynb) \| [Gemini](./7_chains_closure_model_gemini.ipynb) | 在函式內部保有完整邏輯控制權 |
| **8. 並行模型鏈** | 多模型並行呼叫 | [Ollama](./8_chains_parallel_model_ollama.ipynb) \| [Gemini](./8_chains_parallel_model_gemini.ipynb) | 同時從多個角度產出分析報告，縮短等待時間 |
| **9. 動態提示鏈（推薦）** | 動態提示準備 | [Ollama](./9_chains_dynamic_prompt_ollama.ipynb) \| [Gemini](./9_chains_dynamic_prompt_gemini.ipynb) | **最佳實踐**：Lambda 只負責準備資料，不直接呼叫模型 |
| **10. Lambda 模型整合** | 四種方法綜合比較 | [Ollama](./10_chains_lambda_integration_ollama.ipynb) \| [Gemini](./10_chains_lambda_integration_gemini.ipynb) | 對照比較不同整合寫法的差異與適用場景 |

[↑ 回到本章導覽](#第-6-章-鏈chains)

---

## 快速動手試試

### 1. 確認必要套件與環境變數

在專案根目錄執行以下指令，安裝課程鎖定的套件版本：

```bash
uv sync
```

若使用 Conda 或 pip，請先啟用虛擬環境，再於專案根目錄執行 `pip install -r requirements.txt`。

> 請勿單獨執行 `pip install langchain`。課程範例採用 LangChain 0.3 寫法，未指定版本會裝到 1.x，執行時會出現 `ModuleNotFoundError`。

若使用 Gemini，請確認專案根目錄的 `.env` 檔案已設定 `GOOGLE_API_KEY`。

### 2. 執行第一個基礎鏈

```python
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain_ollama.llms import OllamaLLM

# 1. 建立模型、提示樣板與輸出解析器
model = OllamaLLM(model="llama3.2:latest")
prompt = ChatPromptTemplate.from_template("請用三點條列介紹 {topic}")
parser = StrOutputParser()

# 2. 使用 LCEL 管道符號 | 串接成鏈
chain = prompt | model | parser

# 3. 執行並印出純文字結果
result = chain.invoke({"topic": "人工智慧在辦公自動化的應用"})
print(result)
```

#### 讀懂這段程式

- **`StrOutputParser()`**：負責將模型回傳的訊息物件，自動擷取出純文字字串，方便直接印出或傳給下一個步驟。
- **自動支援的三種執行方式**：只要是用 LCEL 組裝出的 `chain`，都會內建支援：
  - `chain.invoke(input)`：單次呼叫並等待完整結果。
  - `chain.stream(input)`：**串流（Streaming）** 逐字輸出結果。
  - `chain.batch([input1, input2])`：**批次處理（Batch Processing）** 多筆資料。

---

## 常見問題與實戰案例

### 實戰案例程式

- **案例 1：智慧客服分流系統（分支鏈 ＋ 擴展鏈）**：自動辨識客戶問題類型並提供對應回覆，程式位於 [case1_customer_service_system.py](./case1_customer_service_system.py)。
- **案例 2：內容多維度分析與報告生成（並行鏈 ＋ 擴展鏈）**：同時分析文章優缺點並彙整報告，程式位於 [case2_content_analysis_system.py](./case2_content_analysis_system.py)。

### 常見問題速查

- **Q1：什麼時候該用分支鏈，什麼時候用並行鏈？**
  - **分支鏈**：依條件只挑選 **其中一條** 路徑執行（例如正面評價走致謝、負面評價走致歉）。
  - **並行鏈**：對同一份資料 **同時執行多條** 路徑，最後再合併結果（例如同時做翻譯與摘要）。
- **Q2：實務上最推薦哪一種寫法？**
  - 建議優先採用第 9 個範例的 **動態提示鏈** 模式，讓資料整理函式只負責組裝資料字典，再交由標準的 `prompt | model` 處理，程式結構最清晰且支援串流與批次執行。

<details>
<summary>展開查看官方延伸學習文件連結</summary>

- [LangChain 官方文件](https://python.langchain.com/)
- [LCEL 詳細指南](https://python.langchain.com/docs/expression_language/)
- [LangChain GitHub 儲存庫](https://github.com/langchain-ai/langchain)
- [Gradio 官方文件](https://www.gradio.app/)

</details>

[↑ 回到本章導覽](#第-6-章-鏈chains)

---

## 自我檢核

1. 成功執行 [1_chains_basics_ollama.ipynb](./1_chains_basics_ollama.ipynb) 或 Gemini 版本，確認能透過 `|` 符號串接 `prompt | model | parser` 並印出結果。
2. 完成 [quiz_chains.md](./quiz_chains.md) 中的 10 題複習選擇題，檢驗自己對 `RunnableParallel` 與 `RunnableBranch` 的理解。
3. 嘗試執行一個實戰案例（例如 [case1_customer_service_system.py](./case1_customer_service_system.py)），觀察不同輸入文字是否會觸發不同的分支回覆。

---

[⬅️ 上一章：第 5 章 提示樣板](../2_prompt_templates/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 7 章 檢索增強生成（RAG） ➔](../4_rag/README.md)
