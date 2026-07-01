from app.ai.providers.provider_factory import ProviderFactory
from app.ai.schema import AIAnalysis


class AIService:
    """
    Single entry point for all AI operations.
    No other module should directly access ProviderFactory.
    """
    _provider = None

    def __init__(self):

        if AIService._provider is None:
            AIService._provider = ProviderFactory.create()

        self.provider = AIService._provider

    def analyze(self, prompt: str) -> AIAnalysis:
        return self.provider.analyze(prompt)

    def generate(self, prompt: str) -> str:
        return self.provider.generate(prompt)