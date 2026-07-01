from sqlalchemy.orm import Session

from app.ai.service import AIService
from app.logs.service import LogService
from app.agents.orchestrator import AgentOrchestrator
from app.reports.generator import ReportGenerator
orchestrator = AgentOrchestrator()


class InvestigationService:

    @staticmethod
    def run(db: Session):

        # Collect error logs from database
        error_logs = LogService.get_errors(db)

        if not error_logs:
            return {
                "status": "failed",
                "message": "No error logs found. Please collect logs first."
            }

        # Use the latest 50 errors to keep prompts concise
        prompt = "\n".join(
            [
                f"{log.timestamp} {log.tag}: {log.message}"
                for log in error_logs[:50]
            ]
        )

        ai = AIService()

        ai_result = ai.analyze(prompt)

        reports = ReportGenerator.generate(ai_result)

        orchestrator = AgentOrchestrator()

        orchestrator = AgentOrchestrator()

        investigation_context = f"""
        Summary:
        {ai_result.summary}

        Severity:
        {ai_result.severity}

        Root Cause:
        {ai_result.root_cause}

        Recommendations:
        {chr(10).join(ai_result.recommendations)}
        """

        agent_results = orchestrator.execute(
            investigation_context
        )

        return {
            "status": "completed",
            "analysis": ai_result.model_dump(),
            "reports": reports,
            "agents": agent_results
        }