import os
import requests
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")


@app.get("/")
def home():
    return {
        "status": "online",
        "service": "Bank Nifty AI Alert"
    }


@app.post("/webhook")
async def webhook(request: Request):
    # Support secret via header, query parameter (?secret=...), or JSON body
    secret_header = request.headers.get("X-Webhook-Secret")
    secret_query = request.query_params.get("secret")
    data = await request.json()
    secret_body = data.get("secret")

    provided_secret = secret_header or secret_query or secret_body

    if WEBHOOK_SECRET and provided_secret != WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Unauthorized")

    message = f"""
🚨 BANK NIFTY ALERT

Symbol: {data.get("symbol", "N/A")}
Timeframe: {data.get("timeframe", "N/A")}
Price: {data.get("price", "N/A")}

Signal:
{data.get("signal", "N/A")}

Message:
{data.get("message", "N/A")}
"""

    telegram_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    response = requests.post(
        telegram_url,
        json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        },
        timeout=5
    )

    response.raise_for_status()

    return {
        "status": "received",
        "telegram": "sent"
    }
