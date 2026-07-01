from concurrent.futures import ThreadPoolExecutor

from app.agents.root_cause_agent import RootCauseAgent
from app.agents.risk_agent import RiskAgent


class AgentOrchestrator:

    def __init__(self):
        self.root = RootCauseAgent()
        self.risk = RiskAgent()

    def execute(self, report):

        with ThreadPoolExecutor(max_workers=2) as executor:

            root_future = executor.submit(
                self.root.execute,
                report
            )

            risk_future = executor.submit(
                self.risk.execute,
                report
            )

            return {
                "root_cause": root_future.result(),
                "risk": risk_future.result()
            }