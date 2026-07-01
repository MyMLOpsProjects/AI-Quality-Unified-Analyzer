from sqlalchemy.orm import Session

from app.ai.providers.provider_factory import ProviderFactory
from app.ai.prompts.crash_prompt import build_crash_prompt
from app.logs.repository import LogRepository


class CrashAgent:

    def analyze(self, db: Session):

        logs = LogRepository.get_by_level(db, "E")[:100]

        prompt = build_crash_prompt(logs)

        provider = ProviderFactory.create()

        return provider.analyze(prompt)