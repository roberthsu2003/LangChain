[課程總覽](../../README.md) › [第 0 章 何謂 AI 代理](../何謂AIAgent/README.md) › 第 1 章 建立 LangChain 開發環境

**學習進度**：[第 0 章 何謂 AI 代理](../何謂AIAgent/README.md) ➔ **第 1 章 建立開發環境** ➔ [第 3 章 本機模型 Ollama](../0_連結ollama/README.md)

# 第 1 章 建立 LangChain 開發環境

**本章導覽** ｜ [三種建置方式比較](#三種建置方式比較) ｜ [方法一：本機直接安裝（Miniconda）](#方法一：本機直接安裝miniconda) ｜ [方法二：使用容器環境（Docker）](#方法二：使用容器環境docker) ｜ [方法三：使用 uv 快速建置（推薦）](#方法三：使用-uv-快速建置推薦) ｜ [自我檢核](#自我檢核)

## 為什麼需要獨立的開發環境

在學習過程中，我們會安裝 LangChain、Gradio 等多個 Python 套件。如果直接安裝在電腦系統預設的 Python 裡，很容易與其他軟體發生套件版本衝突。因此，我們會先建立一個獨立的 **虛擬環境（Virtual Environment）** 或 **容器（Container）**，讓課程程式在乾淨、隔離的空間裡執行。

## 三種建置方式比較

本單元提供三種環境建置方式，請依自己的電腦習慣 **三擇一** 即可：

![本機 Miniconda 與 Docker 容器兩種開發環境建置方式比較](./images/dev-env-comparison.svg)

| 建置方式 | 適合對象 | 優點 | 注意事項 |
| :--- | :--- | :--- | :--- |
| **方法一：Miniconda** | 習慣用 Conda 管理環境的學習者 | 圖形與教學資源豐富 | 安裝套件速度較慢，需手動對照套件清單 |
| **方法二：Docker** | 希望與教學環境完全一致的學習者 | 環境完全隔離，不影響主機系統 | 需先安裝並啟動 Docker Desktop |
| **方法三：uv（推薦）** | 想一鍵還原專案完整環境的學習者 | 安裝速度極快，自動依鎖定檔還原精確版本 | 需透過終端機執行 `uv` 指令 |

---

## 方法一：本機直接安裝（Miniconda）

適合初次接觸 Python、希望直接在電腦上管理環境的學習者。

1. **安裝程式碼編輯器**：下載並安裝 **整合開發環境（IDE）**，建議使用 VS Code 或 Cursor。
2. **安裝編輯器擴充套件**：開啟編輯器後，在擴充功能市集搜尋並安裝以下兩個套件：
   - `Python`（提供 Python 語法支援與執行功能）
   - `Jupyter`（提供 `.ipynb` 互動式筆記本執行環境）
3. **設定版本控制工具 Git**：依教學文件完成 Git 與編輯器的基本設定，方便後續下載與更新課程程式碼。
   - 參考指南：[VS Code 與 Git 基本設定](https://github.com/roberthsu2003/python/tree/master/vscode%E8%A8%AD%E5%AE%9A)
4. **安裝 Miniconda**：Miniconda 是輕量級的 Python **套件管理（Package Management）** 與虛擬環境工具，請依指南完成安裝與初始化。
   - 參考指南：[Miniconda 基本設定與常用指令](https://github.com/roberthsu2003/python/tree/master/mini_conda)
5. **下載課程專案**：連線至 GitHub，將本課程專案複製（Clone）到電腦的資料夾中，並用編輯器開啟該資料夾。
6. **安裝課程所需的 Python 套件**：在編輯器的終端機（Terminal）切換至專案根目錄，依序建立 Python 3.11 虛擬環境、啟用環境，再安裝課程指定版本的套件：

```bash
conda create -n langchain python=3.11 -y
conda activate langchain
pip install -r requirements.txt
```

> 請勿改用 `conda install langchain`。課程範例採用 LangChain 0.3 寫法，`requirements.txt` 已限制版本；未指定版本可能裝到 1.x，執行時會出現 `ModuleNotFoundError`。

7. **安裝本機模型工具 Ollama**：若想在自己電腦離線執行 **大型語言模型（LLM）**，請安裝 Ollama：
   - [Ollama 官方下載頁面](https://ollama.com/download)
   - [本機安裝與操作教學](https://github.com/roberthsu2003/huggingFace_api/tree/main/%E9%80%9A%E7%94%A8%E8%AA%9E%E8%A8%80/ollama#%E6%9C%AC%E6%A9%9F%E5%AE%89%E8%A3%9DOllama)

> **常見問題排除**：如果在終端機輸入 `conda` 時出現「找不到指令（command not found）」，請確認安裝 Miniconda 時有執行初始化（`conda init`），並重新開啟終端機視窗後再試一次。

[↑ 回到本章導覽](#第-1-章-建立-langchain-開發環境)

---

## 方法二：使用容器環境（Docker）

適合希望所有工具與版本完全一致、不想在電腦主系統安裝大量套件的學習者。

1. **安裝程式碼編輯器**：下載並安裝 VS Code 或 Cursor。
2. **安裝編輯器擴充套件**：除了 `Python` 與 `Jupyter` 之外，額外搜尋並安裝：
   - `Dev Containers`（讓編輯器可以直接連進 Docker 容器內寫程式）
3. **安裝 Docker**：下載並安裝 Docker Desktop，安裝完成後請先啟動它，確認背景服務正在執行。
4. **建立課程專用的開發容器**：開啟終端機，執行以下指令下載並啟動預先配置好的 **開發環境容器（Dev Container）**（容器名稱設為 `langchain-dev`）：

```bash
docker run -it --name langchain-dev -d roberthsu2003/conda_uv_npx
```

5. **在容器內下載課程專案**：透過編輯器的 `Dev Containers` 功能連線進入 `langchain-dev` 容器後，連線 GitHub 並下載（Clone）本課程專案。
6. **安裝課程所需的 Python 套件**：在容器內的終端機切換至專案根目錄，依序執行以下指令：

```bash
conda create -n langchain python=3.11 -y
conda activate langchain
pip install -r requirements.txt
```

> 請勿改用 `conda install langchain`。課程範例採用 LangChain 0.3 寫法，`requirements.txt` 已限制版本；未指定版本可能裝到 1.x，執行時會出現 `ModuleNotFoundError`。

7. **在本機電腦安裝 Ollama**：Ollama 建議直接安裝在你的主機電腦（而非容器內），以直接發揮電腦的顯示卡與記憶體效能：
   - [Ollama 官方下載頁面](https://ollama.com/download)
   - [本機安裝與操作教學](https://github.com/roberthsu2003/huggingFace_api/tree/main/%E9%80%9A%E7%94%A8%E8%AA%9E%E8%A8%80/ollama#%E6%9C%AC%E6%A9%9F%E5%AE%89%E8%A3%9DOllama)

> **常見問題排除**：執行 `docker run` 時若提示無法連線至 Docker Daemon，請先確認 Docker Desktop 應用程式已經開啟且左下角顯示為運行中（Running）。

[↑ 回到本章導覽](#第-1-章-建立-langchain-開發環境)

---

## 方法三：使用 uv 快速建置（推薦）

`uv` 是新一代的高速 Python 套件與虛擬環境管理工具。本課程專案根目錄已預先配置好 `pyproject.toml`（專案相依清單）、`uv.lock`（套件版本鎖定檔）與 `.python-version`（指定 Python `3.11`），因此只要一條指令就能完整還原課程所需的全部環境。

1. **安裝程式碼編輯器與 Git**：下載並安裝 VS Code 或 Cursor，並安裝 `Python` 與 `Jupyter` 擴充套件。
2. **下載課程專案**：連線至 GitHub，將本課程專案複製（Clone）到電腦的資料夾中，並用編輯器開啟該資料夾。
3. **安裝 `uv`**：開啟終端機，依你的作業系統執行對應的安裝指令：
   - **macOS / Linux**：
     ```bash
     curl -LsSf https://astral.sh/uv/install.sh | sh
     ```
     （macOS 若已安裝 Homebrew，也可執行 `brew install uv`）
   - **Windows（PowerShell）**：
     ```powershell
     powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
     ```
   安裝完成後，請重新開啟終端機，並輸入 `uv --version` 確認是否顯示版本號。
4. **一鍵建立虛擬環境並安裝套件**：在專案根目錄的終端機執行：

```bash
uv sync
```

`uv` 會自動下載 `.python-version` 指定的 Python 3.11、在專案內建立 `.venv` 虛擬環境，並安裝 `uv.lock` 鎖定的所有課程套件（包含 LangChain、Gradio、向量資料庫等）。

5. **使用虛擬環境執行程式**：你有兩種執行方式可以選擇：
   - **方式 A（推薦）**：直接在指令前加上 `uv run`，不需手動切換環境：
     ```bash
     uv run python 你的程式.py
     ```
   - **方式 B**：先啟動 `.venv` 虛擬環境再執行 `python`：
     - macOS / Linux：
       ```bash
       source .venv/bin/activate
       ```
     - Windows（PowerShell）：
       ```powershell
       .venv\Scripts\activate
       ```
   - **VS Code / Cursor 選擇直譯器**：在 `.ipynb` 筆記本右上角點選「選擇核心（Select Kernel）」→「Python Environments」，選取專案內的 `.venv` 即可執行。
6. **安裝本機模型工具 Ollama**：若想在自己電腦離線執行大型語言模型，請安裝 Ollama：
   - [Ollama 官方下載頁面](https://ollama.com/download)
   - [本機安裝與操作教學](https://github.com/roberthsu2003/huggingFace_api/tree/main/%E9%80%9A%E7%94%A8%E8%AA%9E%E8%A8%80/ollama#%E6%9C%AC%E6%A9%9F%E5%AE%89%E8%A3%9DOllama)

> **補充說明（第 10 章部署後端）**：第 10 章的 LINE 與 Vercel 部署後端（`講義/6_deployment/backend/requirements.txt`）包含 `fastapi` 與 `line-bot-sdk` 等部署專用套件，若要在本機測試該後端，可額外執行：
> ```bash
> uv pip install -r 講義/6_deployment/backend/requirements.txt
> ```

> **常見問題排除**：
> - **輸入 `uv` 出現「找不到指令（command not found）」**：請關閉終端機視窗後重新開啟，讓系統重新讀取環境變數 `PATH`。
> - **執行 `uv sync` 時顯示找不到專案設定**：請先用 `cd` 切換到包含 `pyproject.toml` 的專案根目錄再執行。

[↑ 回到本章導覽](#第-1-章-建立-langchain-開發環境)

---

## 自我檢核

完成上述任一方法後，請在終端機執行以下指令，確認環境可以正常運作：

```bash
python -c "import langchain, dotenv, gradio; print('環境建置成功！')"
```

（若使用 `uv` 且尚未啟動 `.venv`，請改執行 `uv run python -c "import langchain, dotenv, gradio; print('環境建置成功！')"`）

- **預期結果**：終端機印出 `環境建置成功！`，且沒有出現 `ModuleNotFoundError` 錯誤訊息。
- **如果出現錯誤**：請檢查編輯器右下角或終端機前方是否已切換到正確的 Conda 或 `.venv` 虛擬環境，再重新執行安裝指令。

---

[⬅️ 上一章：第 0 章 何謂 AI 代理](../何謂AIAgent/README.md) ｜ [🏠 回課程總覽](../../README.md) ｜ [下一章：第 3 章 本機模型 Ollama ➔](../0_連結ollama/README.md)
