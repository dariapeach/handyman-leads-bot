from datetime import datetime

from app.db import SessionLocal
from app.models import Keyword, Location, Post, SystemState
from app.services.lead_source_factory import get_lead_source
from app.services.telegram_client import TelegramClient


class MonitorService:
    def __init__(self):
        self.source = get_lead_source()
        self.telegram = TelegramClient()

    def run_once(self):
        db = SessionLocal()
        try:
            state = db.query(SystemState).first()
            if not state:
                return 0

            locations = db.query(Location).filter(Location.is_active == True).all()
            keywords = db.query(Keyword).filter(Keyword.is_active == True).all()

            new_count = 0

            for location in locations:
                for keyword in keywords:
                    results = self.source.search(
                        keyword=keyword.phrase,
                        location=location,
                    )

                    for item in results:
                        exists = (
                            db.query(Post)
                            .filter(Post.source_post_id == item["source_post_id"])
                            .first()
                        )

                        if exists:
                            continue

                        post = Post(
                            source=item["source"],
                            source_post_id=item["source_post_id"],
                            title=item["title"],
                            body=item.get("body"),
                            url=item.get("url"),
                            keyword=keyword.phrase,
                            location_name=location.name,
                        )
                        db.add(post)
                        db.commit()

                        text = (
                            f"🛠️ New Lead Found\n\n"
                            f"Location: {location.name}\n"
                            f"Keyword: {keyword.phrase}\n"
                            f"Title: {item['title']}\n"
                            f"Link: {item.get('url', '')}"
                        )
                        self.telegram.send_message(text)
                        new_count += 1

            state.last_run_at = datetime.utcnow()
            state.last_error = None
            db.commit()

            return new_count

        except Exception as e:
            state = db.query(SystemState).first()
            if state:
                state.last_error = str(e)
                db.commit()
            raise
        finally:
            db.close()