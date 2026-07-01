from app.reports.json_generator import (
    JsonReportGenerator
)

from app.reports.html_generator import (
    HtmlReportGenerator
)


class ReportGenerator:

    @staticmethod
    def generate(ai_result):

        report = {

            "summary":
                ai_result.summary,

            "severity":
                ai_result.severity,

            "root_cause":
                ai_result.root_cause,

            "recommendations":
                ai_result.recommendations,

            "confidence":
                ai_result.confidence
        }

        return {

            "json":
                JsonReportGenerator.generate(
                    report
                ),

            "html":
                HtmlReportGenerator.generate(
                    report
                )
        }