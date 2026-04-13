import requests
from app.config import settings


class TelegramClient:
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.chat_id = settings.TELEGRAM_CHAT_ID

    def send_message(self, text: str):
        if not self.token or not self.chat_id:
            print("Telegram not configured")
            return

        url = f"https://api.telegram.org/bot{self.token}/sendMessage"

        payload = {
            "chat_id": self.chat_id,
            "text": text,
        }

        response = requests.post(url, json=payload)

        if response.status_code != 200:
            print("Telegram error:", response.text)