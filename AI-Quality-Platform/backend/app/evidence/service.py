from app.devices.adb_service import ADBService
from app.evidence.collector import EvidenceCollector


class EvidenceService:

    @staticmethod
    def collect():

        devices = ADBService.get_connected_devices()

        if not devices:
            raise Exception("No Android device connected")

        serial = devices[0]

        session = EvidenceCollector.create_session()

        return {
            "battery": str(EvidenceCollector.battery(serial, session)),
            "memory": str(EvidenceCollector.memory(serial, session)),
            "cpu": str(EvidenceCollector.cpu(serial, session)),
            "activity": str(EvidenceCollector.activity(serial, session)),
            "properties": str(EvidenceCollector.properties(serial, session)),
        }