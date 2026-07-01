from app.logs.repository import LogRepository

from app.timeline.event_detector import EventDetector


class TimelineService:

    @staticmethod
    def build(db):

        logs = LogRepository.get_all(db, limit=500)

        timeline = []

        for log in reversed(logs):

            timeline.append({

                "timestamp": log.timestamp,

                "level": log.level,

                "tag": log.tag,

                "event": EventDetector.detect(log.message),

                "confidence": 1.0

            })

        return timeline