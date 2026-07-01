from pathlib import Path
from datetime import datetime


class HtmlReportGenerator:

    REPORT_DIR = Path("reports/html")

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    @staticmethod
    def generate(report):

        filename = datetime.now().strftime(
            "report_%Y%m%d_%H%M%S.html"
        )

        outfile = (
            HtmlReportGenerator.REPORT_DIR
            / filename
        )

        html = f"""
        <html>
        <body>

        <h1>AQUA Investigation Report</h1>

        <h2>Summary</h2>
        <p>{report["summary"]}</p>

        <h2>Severity</h2>
        <p>{report["severity"]}</p>

        <h2>Root Cause</h2>
        <p>{report["root_cause"]}</p>

        </body>
        </html>
        """

        outfile.write_text(html)

        return str(outfile)