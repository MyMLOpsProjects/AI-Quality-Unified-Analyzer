import json
from pathlib import Path
from datetime import datetime


class JsonReportGenerator:

    REPORT_DIR = Path("reports/json")

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    @staticmethod
    def generate(data):

        filename = datetime.now().strftime(
            "report_%Y%m%d_%H%M%S.json"
        )

        report_file = (
            JsonReportGenerator.REPORT_DIR
            / filename
        )

        with open(report_file, "w") as f:

            json.dump(
                data,
                f,
                indent=4
            )

        return str(report_file)