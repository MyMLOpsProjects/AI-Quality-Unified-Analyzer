from sqlalchemy.orm import Session

from app.devices.adb_service import ADBService

from app.logs.collector import LogCollector

from app.logs.parser import LogParser

from app.logs.repository import LogRepository


class LogService:

    @staticmethod
    def collect(db: Session):

        serial = ADBService.get_connected_devices()[0]

        file = LogCollector.collect(serial)

        logs = LogParser.parse_file(file)

        count = LogRepository.save_all(db, logs)

        return count

    @staticmethod
    def get_logs(db, limit=100):
        return LogRepository.get_all(db, limit)

    @staticmethod
    def get_errors(db):
        return LogRepository.get_by_level(db, "E")

    @staticmethod
    def get_warnings(db):
        return LogRepository.get_by_level(db, "W")

    @staticmethod
    def search_tag(db, tag):
        return LogRepository.search_by_tag(db, tag)

    @staticmethod
    def stats(db):
        return LogRepository.get_statistics(db)