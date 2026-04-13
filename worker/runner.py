import time

from app.db import Base, SessionLocal, engine
from app.models import SystemState
from app.services.monitor_service import MonitorService


def ensure_tables():
    Base.metadata.create_all(bind=engine)


def main():
    ensure_tables()
    monitor = MonitorService()

    print("Worker started...")

    while True:
        db = SessionLocal()
        try:
            state = db.query(SystemState).first()

            if state and state.monitor_enabled:
                print("Monitoring is ON. Running scan...")
                try:
                    count = monitor.run_once()
                    print(f"Scan complete. New posts found: {count}")
                except Exception as e:
                    print("Worker error:", str(e))

                sleep_seconds = state.poll_seconds if state.poll_seconds else 300
            else:
                sleep_seconds = 10
        finally:
            db.close()

        time.sleep(sleep_seconds)


if __name__ == "__main__":
    main()