from openai import OpenAI

from app.config.settings import settings
from app.ai.schema import AIAnalysis


class OpenAIProvider:

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY
        )

    def analyze(self, prompt: str) -> AIAnalysis:

        response = self.client.responses.parse(
            model=settings.OPENAI_MODEL,
            input=prompt,
            text_format=AIAnalysis
        )

        return response.output_parsed

    def generate(self, prompt: str) -> str:

        response = self.client.responses.create(
            model=settings.OPENAI_MODEL,
            input=prompt
        )

        return response.output_text