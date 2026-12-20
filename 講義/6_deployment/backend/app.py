"""
LangChain 實戰部署後端（FastAPI）
同時提供：
1. POST /api/chat：給 Vercel 網頁前端呼叫的對話 API
2. POST /line/webhook：給 LINE Messaging API 呼叫的 Webhook 端點
"""

import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from linebot.v3 import WebhookHandler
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
def web_chat(payload: ChatRequest):
    """提供 Vercel 網頁前端呼叫的對話 API。"""
    user_text = payload.message.strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="請輸入問題內容")
    try:
        reply = ask_ai(user_text)
        return {"reply": reply}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"AI 處理失敗：{exc}") from exc


# LINE Messaging API 設定（若未設定則僅停用 LINE 功能，不影響網頁 API）
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET", "")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN", "")
line_handler = WebhookHandler(LINE_CHANNEL_SECRET) if LINE_CHANNEL_SECRET else None


@app.post("/line/webhook")
async def line_webhook(
    request: Request,
    x_line_signature: str | None = Header(default=None),
):
    """接收 LINE 平台傳來的 Webhook 事件並驗證簽章。"""
    if not line_handler or not LINE_CHANNEL_ACCESS_TOKEN:
        raise HTTPException(status_code=503, detail="尚未設定 LINE 環境變數")
    if not x_line_signature:
        raise HTTPException(status_code=400, detail="缺少 X-Line-Signature 標頭")

    body = (await request.body()).decode("utf-8")
    try:
        line_handler.handle(body, x_line_signature)
    except InvalidSignatureError as exc:
        raise HTTPException(status_code=400, detail="LINE 簽章驗證失敗") from exc

    return {"status": "ok"}


if line_handler:

    @line_handler.add(MessageEvent, message=TextMessageContent)
    def handle_line_text(event: MessageEvent):
        """處理使用者傳來的文字訊息並透過 LINE Messaging API 回覆。"""
        user_text = event.message.text.strip()
        try:
            reply_text = ask_ai(user_text)
        except Exception:
            reply_text = "目前 AI 服務忙碌中，請稍後再試。"

        config = Configuration(access_token=LINE_CHANNEL_ACCESS_TOKEN)
        with ApiClient(config) as api_client:
            line_bot_api = MessagingApi(api_client)
            line_bot_api.reply_message_with_http_info(
                ReplyMessageRequest(
                    reply_token=event.reply_token,
                    messages=[TextMessage(text=reply_text)],
                )
            )
