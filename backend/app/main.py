from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.models import ClaimInput, Signal
from app.services.store import store
from app.services.telegram_alert import send_alert

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "frontend"
app = FastAPI(title="Fraud Signal Watch", version="1.0.0")
app.mount("/assets", StaticFiles(directory=FRONTEND / "assets"), name="assets")


@app.get("/health")
def health() -> dict[str, object]:
    return {"status": "ok", "signals": len(store.signals), "telegram_configured": bool(__import__("os").getenv("TELEGRAM_BOT_TOKEN"))}


@app.get("/api/feed")
def feed() -> list[Signal]:
    return store.feed()


@app.get("/api/campaigns")
def campaigns():
    return store.campaigns()


@app.post("/api/ingest")
def ingest(claim: ClaimInput) -> dict[str, object]:
    try:
        signal = store.add(claim)
        return {"signal": signal, "alert_sent": send_alert(signal)}
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Không thể hoàn tất xử lý tín hiệu.") from exc


@app.get("/")
def home() -> FileResponse:
    return FileResponse(FRONTEND / "index.html")
