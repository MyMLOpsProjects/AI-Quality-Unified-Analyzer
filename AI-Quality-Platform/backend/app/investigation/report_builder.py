class ReportBuilder:

    @staticmethod
    def build(
        device,
        evidence_folder,
        log_count,
        ai_result,
    ):

        return {
            "device": device,
            "evidence_folder": evidence_folder,
            "log_count": log_count,
            "ai_summary": ai_result.summary,
            "status": "Completed",
        }