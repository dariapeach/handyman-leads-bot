from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from app.db import SessionLocal
from app.models import Location
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/locations", response_class=HTMLResponse)
def list_locations(request: Request):
    db = SessionLocal()
    try:
        locations = db.query(Location).order_by(Location.id.desc()).all()
        return templates.TemplateResponse(
            request=request,
            name="locations.html",
            context={
                "locations": locations,
            },
        )
    finally:
        db.close()


@router.post("/locations")
def create_location(
    name: str = Form(...),
    latitude: float = Form(...),
    longitude: float = Form(...),
    radius_miles: float = Form(...),
):
    db = SessionLocal()
    try:
        location = Location(
            name=name.strip(),
            latitude=latitude,
            longitude=longitude,
            radius_miles=radius_miles,
            is_active=True,
        )
        db.add(location)
        db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/locations", status_code=303)

@router.post("/locations/{location_id}/toggle")
def toggle_location(location_id: int):
    db = SessionLocal()
    try:
        location = db.query(Location).filter(Location.id == location_id).first()
        if location:
            location.is_active = not location.is_active
            db.commit()
    finally:
        db.close()

    return RedirectResponse(url="/locations", status_code=303)