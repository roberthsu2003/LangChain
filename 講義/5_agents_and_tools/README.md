[課程總覽](../../README.md) › [第 7 章 檢索增強生成（RAG）](../4_rag/README.md) › 第 8 章 代理與工具（Agents & Tools）

**學習進度**：[第 7 章 檢索增強生成（RAG）](../4_rag/README.md) ➔ **第 8 章 代理與工具** ➔ [第 9 章 簡單範例](../簡單範例/README.md)

# 第 8 章 代理與工具（Agents & Tools）

**本章導覽** ｜ [什麼是 AI 代理與工具](#什麼是-ai-代理與工具) ｜ [架構運作圖解](#架構運作圖解) ｜ [教學範例一覽](#教學範例一覽) ｜ [建立自訂工具的三種方式](#建立自訂工具的三種方式) ｜ [快速動手試試](#快速動手試試) ｜ [Agent、Chain 與 RAG 比較](#agentchain-與-rag-比較) ｜ [自我檢核](#自我檢核)

## 什麼是 AI 代理與工具

當我們需要 AI 完成「幫我查現在幾點，並根據目前時間安排下午會議」或「先查訂單狀態、若已出貨就查物流單號，沒出貨就計算預計到貨日」這類步驟不固定的任務時，單純寫死順序的 **鏈（Chain）** 就不夠用了。

**代理（Agent）** 結合了 **大型語言模型（LLM）** 的推理能力與外部 **工具（Tools）** 的執行能力。系統不會把步驟寫死，而是讓模型自己決定何時呼叫哪個工具、取得結果後再思考下一步，直到完成任務。

---

## 架構運作圖解

![代理與工具協作架構：AgentExecutor 協調模型、提示樣板與三種工具定義方式](./images/agent-tools-architecture.svg)

---

## 教學範例一覽

### 1. 基礎入門

| 範例 | 核心內容 | 檔案 | 完成後能學會 |
| :--- | :--- | :--- | :--- |
| **Agent 與 Tools 基礎** | ReAct 代理 ＋ 時間查詢工具 | [1_agent_and_tools_basics.py](./1_agent_and_tools_basics.py) | 觀察 `verbose=True` 印出的「思考 → 行動 → 觀察」過程 |

### 2. 代理進階應用（`agent_deep_dive/`）

| 範例 | 核心技術 | 檔案 | 主要用途 |
| :--- | :--- | :--- | :--- |
| **1. 記憶型對話代理** | Structured Chat ＋ Memory | [agent_deep_dive/1_agent_react_chat.py](./agent_deep_dive/1_agent_react_chat.py) | 建立能記住對話歷史且支援多參數工具的代理 |
| **2. 文件檢索代理** | Document Store ＋ Search | [agent_deep_dive/2_agent_react_docstore.py](./agent_deep_dive/2_agent_react_docstore.py) | 讓代理主動在文件庫中檢索資訊 |
| **3. 多代理協作** | Multi-Agent ＋ 任務分配 | [agent_deep_dive/3_multi_agent_collaboration.py](./agent_deep_dive/3_multi_agent_collaboration.py) | 多個專長不同的代理分工完成複雜任務 |

### 3. 實戰案例（Gradio 互動介面）

| 案例 | 核心技術 | 檔案 | 職場應用場景 |
| :--- | :--- | :--- | :--- |
| **案例 1：研究助手代理** | ReAct ＋ 網頁搜尋 ＋ 維基 ＋ 計算器 | [case1_research_assistant.py](./case1_research_assistant.py) | 蒐集資料、彙整研究報告、數據計算 |
| **案例 2：智慧客服代理** | Structured Chat ＋ 記憶 ＋ 自訂工具 | [case2_customer_service_agent.py](./case2_customer_service_agent.py) | 查詢訂單、檢查庫存、回覆常見問題 |

操作說明可參閱 [Agents 與 Tools 實戰案例使用說明](./agents_tools_實戰案例使用說明.md)，並於終端機執行：

```bash
cd 5_agents_and_tools
python case1_research_assistant.py         # 或執行 ./run_case1.sh
python case2_customer_service_agent.py     # 或執行 ./run_case2.sh
```

[↑ 回到本章導覽](#第-8-章-代理與工具agents--tools)

---

## 建立自訂工具的三種方式

LangChain 提供三種定義工具的寫法，可依複雜度選用：

| 建立方式 | 範例檔案 | 適用情境 | 特點 |
| :--- | :--- | :--- | :--- |
| **1. `Tool` 建構子** | [1_tool_constructor.py](./tools_deep_dive/1_tool_constructor.py) | 包裝單一輸入的簡單 Python 函式 | 最直覺，直接傳入 `name`、`func`、`description` |
| **2. `@tool` 裝飾器** | [2_tool_decorator.py](./tools_deep_dive/2_tool_decorator.py) | 中等複雜度的自訂功能 | 語法簡潔，自動將函式的說明文件（Docstring）當作工具描述 |
| **3. 繼承 `BaseTool`** | [3_tool_base_tool.py](./tools_deep_dive/3_tool_base_tool.py) | 需嚴格參數驗證或跨專案重用的複雜工具 | 彈性最大，結構嚴謹 |
| **4. 外部 API 整合** | [4_tool_integration_examples.py](./tools_deep_dive/4_tool_integration_examples.py) | 整合天氣、匯率、翻譯等真實服務 | 示範多種 **應用程式介面（API）** 串接方式 |

> **關鍵提醒**：工具的 `description`（工具描述）非常重要！模型是靠閱讀這段文字來決定「什麼時候該呼叫這個工具」，描述越精準，代理就越不容易選錯工具。

---

## 快速動手試試

以下範例節錄自 [1_agent_and_tools_basics.py](./1_agent_and_tools_basics.py)，示範如何建立一個能查詢目前時間的 **推理與行動（ReAct）** 代理：

```python
import datetime
from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI

load_dotenv()

def get_current_time(*args, **kwargs):
    """回傳目前的系統時間。"""
    return datetime.datetime.now().strftime("%I:%M %p")

tools = [
    Tool(
        name="Time",
        func=get_current_time,
        description="當你需要知道現在幾點時使用",
    ),
]

# ReAct 提示樣板：{tools}、{tool_names} 會填入工具清單，{agent_scratchpad} 會填入先前的思考與工具結果
# Thought / Action / Observation 等英文標記是代理解析回覆的依據，請勿改名
REACT_TEMPLATE = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""
prompt = PromptTemplate.from_template(REACT_TEMPLATE)
llm = ChatOpenAI(model="gpt-4o", temperature=0)

agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=10,       # 限制最多思考步數，避免無限迴圈
    max_execution_time=60,   # 限制最長執行秒數
)

response = agent_executor.invoke({"input": "現在幾點？"})
print(response["output"])
```

#### 讀懂這段程式

- **`REACT_TEMPLATE`**：規定模型依「思考 → 行動 → 觀察」的格式回覆，代理會依 `Action`、`Action Input` 等英文標記解析要呼叫的工具，因此標記名稱不可更改。想讓回答固定使用繁體中文，可在第一行後方加上「請用繁體中文回答 Final Answer」。
- **`verbose=True`**：會在終端機印出代理的每一步思考（Thought）、選用的工具（Action）與工具回傳（Observation），是除錯時最重要的觀察工具。
- **安全上限**：務必設定 `max_iterations` 與 `max_execution_time`，避免模型在工具結果不符合預期時陷入無限循環並消耗大量 API 額度。

[↑ 回到本章導覽](#第-8-章-代理與工具agents--tools)

---

## Agent、Chain 與 RAG 比較

| 比較項目 | Chain（鏈） | RAG（檢索增強生成） | Agent（代理） |
| :--- | :--- | :--- | :--- |
| **執行方式** | 固定順序流程 | 檢索知識 ＋ 模型生成 | 模型自主決策與呼叫工具 |
| **適用場景** | 步驟明確的自動化任務 | 企業文件與知識庫問答 | 步驟不固定、需查外部資料或執行動作 |
| **呼叫成本** | 低（步驟固定） | 中（檢索 ＋ 單次或少次生成） | 較高（可能進行多輪推理與工具呼叫） |
| **可預測性** | 高 | 高 | 中（需搭配清楚提示與步數限制） |

<details>
<summary>展開查看官方參考文件與進階資源</summary>

- [LangChain Agents 官方文件](https://python.langchain.com/docs/modules/agents/)
- [LangChain Tools 官方文件](https://python.langchain.com/docs/modules/tools/)
- [ReAct 原始論文（arXiv）](https://arxiv.org/abs/2210.03629)
- [LangSmith Hub 提示樣板庫](https://smith.langchain.com/hub)

</details>

---

## 自我檢核

1. 執行 [1_agent_and_tools_basics.py](./1_agent_and_tools_basics.py)，在終端機觀察 `verbose=True` 輸出的思考與工具呼叫過程，並獲得正確的目前時間回答。
2. 依序比較 `tools_deep_dive/` 中的三種工具建立寫法，嘗試在 `@tool` 範例中新增一個簡單的單位換算工具並測試。
3. 啟動 [case1_research_assistant.py](./case1_research_assistant.py) 或 [case2_customer_service_agent.py](./case2_customer_service_agent.py)，在 Gradio 介面中測試一個需要呼叫工具才能回答的問題。
4. 完成 [Agents and Tools 章節測驗（10 題選擇題）](./quiz_agents_and_tools.md)。

---

[⬅️ 上一章：第 7 章 檢索增強生成（RAG）](../4_rag/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 9 章 簡單範例 ➔](../簡單範例/README.md)
