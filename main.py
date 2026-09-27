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

                            secret = request.headers.get("X-Webhook-Secret")

                                if WEBHOOK_SECRET and secret != WEBHOOK_SECRET:
                                        raise HTTPException(status_code=401)

                                            data = await request.json()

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

                                                    telegram_url = (
                                                            f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
                                                                )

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