from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.db import SessionLocal
from app.models import Keyword

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/keywords", response_class=HTMLResponse)
def list_keywords(request: Request):
    db = SessionLocal()
    try:
        keywords = db.query(Keyword).order_by(Keyword.id.desc()).all()
        return templates.TemplateResponse(
            request=request,
            name="keywords.html",
            context={
                "keywords": keywords,
            },
        )
    finally:
        db.close()


@router.post("/keywords")
def create_keyword(phrase: str = Form(...)):
    db = SessionLocal()
    try:
        cleaned = phrase.strip()
        if cleaned:
            exists = db.query(Keyword).filter(Keyword.phrase == cleaned).first()
            if not exists:
                db.add(Keyword(phrase=cleaned, is_active=True))
                db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/keywords", status_code=303)

@router.post("/keywords/{keyword_id}/toggle")
def toggle_keyword(keyword_id: int):
    db = SessionLocal()
    try:
        keyword = db.query(Keyword).filter(Keyword.id == keyword_id).first()
        if keyword:
            keyword.is_active = not keyword.is_active
            db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/keywords", status_code=303)