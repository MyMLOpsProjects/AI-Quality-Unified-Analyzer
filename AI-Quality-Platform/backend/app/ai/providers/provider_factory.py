from app.ai.providers.openai_provider import OpenAIProvider


class ProviderFactory:

    @staticmethod
    def create():
        return OpenAIProvider()