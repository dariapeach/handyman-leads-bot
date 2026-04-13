from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.db import SessionLocal
from app.models import SystemState
from app.services.telegram_client import TelegramClient
from app.services.monitor_service import MonitorService

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/system", response_class=HTMLResponse)
def system_page(request: Request):
    db = SessionLocal()
    try:
        state = db.query(SystemState).first()
        return templates.TemplateResponse(
            request=request,
            name="system.html",
            context={
                "state": state,
            },
        )
    finally:
        db.close()


@router.post("/system/start")
def start_monitoring():
    db = SessionLocal()
    try:
        state = db.query(SystemState).first()
        if state:
            state.monitor_enabled = True
            db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/system", status_code=303)


@router.post("/system/stop")
def stop_monitoring():
    db = SessionLocal()
    try:
        state = db.query(SystemState).first()
        if state:
            state.monitor_enabled = False
            db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/system", status_code=303)


@router.post("/system/poll-seconds")
def update_poll_seconds(poll_seconds: int = Form(...)):
    db = SessionLocal()
    try:
        state = db.query(SystemState).first()
        if state:
            state.poll_seconds = poll_seconds
            db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/system", status_code=303)

@router.post("/system/test-telegram")
def test_telegram():
    client = TelegramClient()

    client.send_message(
        "🛠️ Handyman Bot is working!\n\nThis is a test message."
    )

    return RedirectResponse(url="/system", status_code=303)

@router.post("/system/run-once")
def run_once():
    monitor = MonitorService()
    monitor.run_once()
    return RedirectResponse(url="/system", status_code=303)