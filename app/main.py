from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import settings
from app.db import Base, SessionLocal, engine
from app.models import SystemState
from app.routes.keywords import router as keywords_router
from app.routes.locations import router as locations_router
from app.routes.system import router as system_router
from app.routes.posts import router as posts_router

app = FastAPI(title=settings.APP_NAME)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(locations_router)
app.include_router(keywords_router)
app.include_router(system_router)
app.include_router(posts_router)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        existing = db.query(SystemState).first()
        if not existing:
            db.add(SystemState(monitor_enabled=False, poll_seconds=300))
            db.commit()
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    db = SessionLocal()
    try:
        state = db.query(SystemState).first()
        return templates.TemplateResponse(
            request=request,
            name="dashboard.html",
            context={
                "state": state,
            },
        )
    finally:
        db.close()