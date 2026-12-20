"""
LangChain 實戰部署後端（FastAPI）
同時提供：
1. POST /api/chat：給 Vercel 網頁前端呼叫的對話 API
2. POST /line/webhook：給 LINE Messaging API 呼叫的 Webhook 端點
"""

import logging
import os
import secrets
import threading
import time
from collections import deque

from dotenv import load_dotenv
from fastapi import BackgroundTasks, FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from linebot.v3 import WebhookParser
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import (
    ApiClient,
    Configuration,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
)
from linebot.v3.webhooks import MessageEvent, TextMessageContent
from pydantic import BaseModel

load_dotenv()

logger = logging.getLogger("uvicorn.error")

# 用量保護設定（可在環境變數調整）
CHAT_ACCESS_CODE = os.getenv("CHAT_ACCESS_CODE", "").strip()
RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", "20"))
DAILY_LIMIT = int(os.getenv("DAILY_LIMIT", "300"))
MAX_MESSAGE_LENGTH = int(os.getenv("MAX_MESSAGE_LENGTH", "2000"))

if not CHAT_ACCESS_CODE:
    logger.warning("尚未設定 CHAT_ACCESS_CODE，任何人都能呼叫 /api/chat，公開部署前請先設定")


class UsageLimiter:
    """限制整個服務呼叫 AI 的次數，網頁與 LINE 共用同一份額度。

    次數記錄在記憶體，服務重新啟動後會歸零，且只適用於單一伺服器程序。
    """

    def __init__(self, per_minute: int, per_day: int):
        self.per_minute = per_minute
        self.per_day = per_day
        self._calls: deque[float] = deque()  # 最近 24 小時內每次呼叫的時間
        self._lock = threading.Lock()

    def allow(self) -> bool:
        """尚有額度時記錄一次並回傳 True，否則回傳 False。"""
        now = time.monotonic()
        with self._lock:
            while self._calls and now - self._calls[0] >= 86400:
                self._calls.popleft()
            last_minute = sum(1 for called_at in self._calls if now - called_at < 60)
            if len(self._calls) >= self.per_day or last_minute >= self.per_minute:
                return False
            self._calls.append(now)
            return True


usage_limiter = UsageLimiter(RATE_LIMIT_PER_MINUTE, DAILY_LIMIT)

app = FastAPI(title="LangChain 雙前端部署 API", version="1.0.0")

# 設定 CORS，允許 Vercel 網頁前端跨來源呼叫
# 正式上線時可將 ALLOWED_ORIGINS 設為你的 Vercel 網址（例如 https://your-app.vercel.app）
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed_origins],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


def build_chain():
    """建立 LangChain 提示樣板與模型鏈。"""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("尚未設定 GOOGLE_API_KEY 環境變數")

    model_name = os.getenv("GEMINI_MODEL", "gemini-flash-latest")
    llm = ChatGoogleGenerativeAI(model=model_name, google_api_key=api_key)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是一位專業、親切的繁體中文職場 AI 助理，請用條理清楚的方式回答問題。"),
            ("human", "{question}"),
        ]
    )
    return prompt | llm | StrOutputParser()


def ask_ai(question: str) -> str:
    """呼叫 LangChain 產生回答。"""
    chain = build_chain()
    return chain.invoke({"question": question})


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health_check():
    """健康檢查端點，供雲端平台（如 Render）確認服務是否正常啟動。"""
    return {"status": "ok"}


@app.post("/api/chat")
def web_chat(
    payload: ChatRequest,
    x_access_code: str | None = Header(default=None),
):
    """提供 Vercel 網頁前端呼叫的對話 API。"""
    if CHAT_ACCESS_CODE and not secrets.compare_digest(
        (x_access_code or "").encode("utf-8"), CHAT_ACCESS_CODE.encode("utf-8")
    ):
        raise HTTPException(status_code=401, detail="通行碼錯誤或未填寫")

    user_text = payload.message.strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="請輸入問題內容")
    if len(user_text) > MAX_MESSAGE_LENGTH:
        raise HTTPException(
            status_code=400, detail=f"問題請勿超過 {MAX_MESSAGE_LENGTH} 個字"
        )
    if not usage_limiter.allow():
        raise HTTPException(status_code=429, detail="已達使用次數上限，請稍後再試")

    try:
        reply = ask_ai(user_text)
        return {"reply": reply}
    except Exception as exc:
        # 完整錯誤只寫入伺服器日誌，避免把內部資訊傳給使用者
        logger.exception("網頁提問的 AI 處理失敗")
        raise HTTPException(
            status_code=500, detail="AI 服務暫時無法回應，請稍後再試"
        ) from exc


# LINE Messaging API 設定（若未設定則僅停用 LINE 功能，不影響網頁 API）
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET", "")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN", "")
line_parser = WebhookParser(LINE_CHANNEL_SECRET) if LINE_CHANNEL_SECRET else None


def reply_line_text(event: MessageEvent):
    """在背景產生回答，並透過 LINE Messaging API 回覆使用者。"""
    user_text = event.message.text.strip()
    try:
        if len(user_text) > MAX_MESSAGE_LENGTH:
            reply_text = f"問題請勿超過 {MAX_MESSAGE_LENGTH} 個字。"
        elif not usage_limiter.allow():
            reply_text = "目前使用人數較多，請稍後再試。"
        else:
            reply_text = ask_ai(user_text)
    except Exception:
        logger.exception("LINE 訊息的 AI 處理失敗")
        reply_text = "目前 AI 服務忙碌中，請稍後再試。"

    try:
        config = Configuration(access_token=LINE_CHANNEL_ACCESS_TOKEN)
        with ApiClient(config) as api_client:
            MessagingApi(api_client).reply_message(
                ReplyMessageRequest(
                    reply_token=event.reply_token,
                    messages=[TextMessage(text=reply_text)],
                )
            )
    except Exception:
        logger.exception("LINE 回覆訊息傳送失敗")


@app.post("/line/webhook")
async def line_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_line_signature: str | None = Header(default=None),
):
    """驗證 LINE 簽章後立即回應，AI 回覆交給背景工作處理。"""
    if not line_parser or not LINE_CHANNEL_ACCESS_TOKEN:
        raise HTTPException(status_code=503, detail="尚未設定 LINE 環境變數")
    if not x_line_signature:
        raise HTTPException(status_code=400, detail="缺少 X-Line-Signature 標頭")

    body = (await request.body()).decode("utf-8")
    try:
        events = line_parser.parse(body, x_line_signature)
    except InvalidSignatureError as exc:
        raise HTTPException(status_code=400, detail="LINE 簽章驗證失敗") from exc

    for event in events:
        if isinstance(event, MessageEvent) and isinstance(
            event.message, TextMessageContent
        ):
            # 一般函式（非 async）會在執行緒池執行，等待 AI 時不會卡住其他請求
            background_tasks.add_task(reply_line_text, event)

    return {"status": "ok"}
