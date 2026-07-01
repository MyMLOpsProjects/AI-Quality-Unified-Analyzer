from sqlalchemy.orm import Session

from app.devices.service import DeviceService
from app.logs.service import LogService
from app.evidence.service import EvidenceService
from app.investigation.service import InvestigationService


class WorkflowService:

    @staticmethod
    def run(db: Session):

        result = {
            "success": True
        }

        # ----------------------------------------
        # Step 1 : Discover Android devices
        # ----------------------------------------

        devices = DeviceService.discover(db)

        result["devices"] = [
            {
                "serial_number": d.serial_number,
                "device_name": d.device_name,
                "manufacturer": d.manufacturer,
                "android_version": d.android_version,
                "status": d.status,
            }
            for d in devices
        ]

        # ----------------------------------------
        # Step 2 : Collect Logcat
        # ----------------------------------------

        log_count = LogService.collect(db)

        result["logs_collected"] = log_count

        # ----------------------------------------
        # Step 3 : Collect Evidence
        # ----------------------------------------

        evidence = EvidenceService.collect()

        result["evidence"] = evidence

        # ----------------------------------------
        # Step 4 : AI Investigation
        # ----------------------------------------

        investigation = InvestigationService.run(db)

        result["investigation"] = investigation

        return result