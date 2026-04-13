from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.db import SessionLocal
from app.models import Post

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/posts", response_class=HTMLResponse)
def list_posts(request: Request):
    db = SessionLocal()
    try:
        posts = db.query(Post).order_by(Post.id.desc()).all()
        return templates.TemplateResponse(
            request=request,
            name="posts.html",
            context={"posts": posts},
        )
    finally:
        db.close()