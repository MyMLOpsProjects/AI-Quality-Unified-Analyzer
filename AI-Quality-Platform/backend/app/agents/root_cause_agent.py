from app.agents.base_agent import BaseAgent
from app.ai.service import AIService


class RootCauseAgent(BaseAgent):

    def __init__(self):
        self.ai = AIService()

    def execute(self, report: str):

        prompt = f"""
You are a Senior Android Debug Engineer.

Analyze the following investigation.

Return:

1. Root Cause

2. Confidence

3. Supporting Evidence

Investigation:

{report}
"""

        return self.ai.generate(prompt)