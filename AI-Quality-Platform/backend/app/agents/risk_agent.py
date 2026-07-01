from app.agents.base_agent import BaseAgent
from app.ai.service import AIService


class RiskAgent(BaseAgent):

    def __init__(self):
        self.ai = AIService()

    def execute(self, report: str):

        prompt = f"""
Analyze this Android investigation.

Return

Business Risk

Technical Risk

Customer Impact

Severity

Investigation:

{report}
"""

        return self.ai.generate(prompt)