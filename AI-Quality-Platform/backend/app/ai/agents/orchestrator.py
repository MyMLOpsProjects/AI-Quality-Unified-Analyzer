from app.ai.agents.crash_agent import CrashAgent


class AgentOrchestrator:

    def __init__(self):

        self.agents = [
            CrashAgent(),
        ]

    def run(self, db):

        results = {}

        for agent in self.agents:

            results[
                agent.__class__.__name__
            ] = agent.analyze(db)

        return results