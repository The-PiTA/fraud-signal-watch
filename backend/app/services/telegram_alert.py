from __future__ import annotations

import os
import requests

from app.models import Signal


def send_alert(signal: Signal) -> bool:
    token, chat_id = os.getenv("TELEGRAM_BOT_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id or signal.severity != "Cao":
        return False
    text = f"⚠️ Tín hiệu rủi ro cao\n{signal.category}\nĐiểm: {signal.score}/100\nNguồn: {signal.source}\n{signal.source_url}"
    response = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", json={"chat_id": chat_id, "text": text, "disable_web_page_preview": True}, timeout=8)
    response.raise_for_status()
    return True
