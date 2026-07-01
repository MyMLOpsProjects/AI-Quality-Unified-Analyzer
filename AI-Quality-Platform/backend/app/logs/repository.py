from sqlalchemy import func
from sqlalchemy.orm import Session

from app.logs.model import AndroidLog


class LogRepository:

    @staticmethod
    def save_all(db: Session, logs):
        objects = [AndroidLog(**item) for item in logs]
        db.bulk_save_objects(objects)
        db.commit()
        return len(objects)

    @staticmethod
    def get_all(db: Session, limit: int = 100):
        return (
            db.query(AndroidLog)
            .order_by(AndroidLog.id.desc())
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_by_level(db: Session, level: str):
        return (
            db.query(AndroidLog)
            .filter(AndroidLog.level == level)
            .order_by(AndroidLog.id.desc())
            .all()
        )

    @staticmethod
    def search_by_tag(db: Session, tag: str):
        return (
            db.query(AndroidLog)
            .filter(AndroidLog.tag.ilike(f"%{tag}%"))
            .all()
        )

    @staticmethod
    def get_statistics(db: Session):
        return (
            db.query(
                AndroidLog.level,
                func.count(AndroidLog.id)
            )
            .group_by(AndroidLog.level)
            .all()
        )