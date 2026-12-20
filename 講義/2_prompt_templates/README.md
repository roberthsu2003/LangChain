[課程總覽](../../README.md) › [第 4 章 聊天模型](../1_chat_models/README.md) › 第 5 章 提示樣板（Prompt Templates）

**學習進度**：[第 4 章 聊天模型](../1_chat_models/README.md) ➔ **第 5 章 提示樣板** ➔ [第 6 章 鏈（Chains）](../3_chains/README.md)

# 第 5 章 提示樣板（Prompt Templates）

**本章導覽** ｜ [為什麼需要提示樣板](#為什麼需要提示樣板) ｜ [運作原理圖解](#運作原理圖解) ｜ [範例程式清單](#範例程式清單) ｜ [核心三大優點與程式解析](#核心三大優點與程式解析) ｜ [自我檢核](#自我檢核)

## 為什麼需要提示樣板

在職場上開發「英文合約翻譯助手」或「客服信件回覆工具」時，如果每次都直接把使用者輸入的一句話丟給 **大型語言模型（LLM）**，回答的語氣與格式往往很不穩定。實務上我們會搭配角色設定、格式要求與範例，再把每次變動的資料填進去。

LangChain 的 **提示樣板（Prompt Template）** 就是用來解決這個問題的工具，它能做到三件事：

1. **結構化與標準化提示**：落實 **提示工程（Prompt Engineering）** 的最佳實踐。
2. **動態插入使用者輸入**：將固定指令與變動資料分離。
3. **提升重複使用性與管理效率**：同一份樣板可在多個流程重複呼叫與統一維護。

---

## 運作原理圖解

![提示樣板將固定格式與動態變數組合成完整提示並送給模型輸出的流程圖](./images/prompt-template-flow.svg)

---

## 範例程式清單

本章提供三個由淺入深的專業翻譯工具範例，以及一個可互動的網頁實作：

1. **純樣板組合（不呼叫模型）**：[1.完整範例_無配合模型.ipynb](./1.完整範例_無配合模型.ipynb)
2. **搭配本機模型 Ollama**：[2.完整範例_配合olloma.ipynb](./2.完整範例_配合olloma.ipynb)
3. **搭配雲端模型 Gemini**：[3.完整範例_配合gemini.ipynb](./3.完整範例_配合gemini.ipynb)
4. **互動網頁介面實作**：[Gradio 提示樣板應用程式說明](./prompt_templates/README_PROMPT_TEMPLATES.md)

---

## 核心三大優點與程式解析

### 1. 結構化與標準化提示

一個高品質的提示詞通常包含以下四個要素：

- **指令（Instruction）**：明確告訴模型要做什麼（例如「請將以下文章翻譯成繁體中文」）。
- **背景脈絡（Context）**：提供角色或情境背景（例如「你是一位專業的法律翻譯員」）。
- **少樣本範例（Few-shot Examples）**：提供一兩組輸入與輸出範例，讓模型對齊格式與語氣。
- **輸入資料（Input）**：使用者實際想處理的文字內容。

以下示範如何用 `PromptTemplate` 建立標準化的翻譯樣板：

```python
from langchain.prompts import PromptTemplate

template_text = """
你是一位專業的繁體中文翻譯家。
請將使用者提供的以下英文句子翻譯成流暢、自然的繁體中文。

英文句子：{english_sentence}
繁體中文翻譯：
"""

prompt_template = PromptTemplate(
    input_variables=["english_sentence"],
    template=template_text,
)

# 動態填入變數產生完整提示
formatted_prompt = prompt_template.format(english_sentence="Hello, how are you?")
print(formatted_prompt)
```

#### 讀懂這段程式

- **`{english_sentence}`**：大括號內是變數名稱，代表這個位置會由外部傳入資料替換。
- **`input_variables`**：列出樣板中會用到的所有變數名稱，與大括號內的名稱必須完全一致。
- **執行結果**：`prompt_template.format(...)` 會輸出組裝好的完整文字，遠比單純傳送 `"Hello, how are you?"` 給模型更加穩定。

<details>
<summary>展開查看 format() 產生的實際提示文字輸出</summary>

```text
你是一位專業的繁體中文翻譯家。
請將使用者提供的以下英文句子翻譯成流暢、自然的繁體中文。

英文句子：Hello, how are you?
繁體中文翻譯：
```

</details>

### 2. 動態插入使用者輸入

透過 `{}` 佔位符，網頁或後端程式可以安全地接收使用者在輸入框填寫的文字，並精確填入樣板的指定位置。這讓「提示詞設計」與「程式邏輯」各自獨立，程式碼更乾淨也更容易除錯。

### 3. 提升重複使用性與接軌下一章

- **重複使用與集中管理**：不同任務（翻譯、摘要、分類）可以各自定義成獨立的 `PromptTemplate` 物件；日後想調整語氣時，只需修改該份樣板即可。
- **與鏈（Chains）整合**：下一章要學的 **鏈（Chains）** 與 **代理（Agent）**，第一步通常就是由 `PromptTemplate` 負責將輸入資料格式化後再送給模型。

[↑ 回到本章導覽](#第-5-章-提示樣板prompt-templates)

---

## 自我檢核

完成本章練習後，請確認你已達成以下目標：

1. 成功執行 [1.完整範例_無配合模型.ipynb](./1.完整範例_無配合模型.ipynb)，觀察變數如何被填入樣板中。
2. 執行 [2.完整範例_配合olloma.ipynb](./2.完整範例_配合olloma.ipynb) 或 [3.完整範例_配合gemini.ipynb](./3.完整範例_配合gemini.ipynb)，取得實際的模型翻譯結果。
3. 嘗試在樣板中新增一個 `{tone}` 變數（例如填入「商業書信語氣」或「輕鬆口語」），確認修改 `input_variables` 後也能正常輸出對應風格的翻譯。

---

[⬅️ 上一章：第 4 章 聊天模型](../1_chat_models/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 6 章 鏈（Chains） ➔](../3_chains/README.md)
