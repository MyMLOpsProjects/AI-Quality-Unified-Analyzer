import ollama

from app.config.settings import settings


class OllamaClient:

    @staticmethod
    def analyze(prompt: str):

        response = ollama.chat(

            model=settings.OLLAMA_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]