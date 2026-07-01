import json

from app.ai.providers.provider_factory import ProviderFactory

from app.test_generator.prompts import TESTCASE_PROMPT


class TestGeneratorService:

    @staticmethod
    def generate(report):

        provider = ProviderFactory.create()

        prompt = f"""

{TESTCASE_PROMPT}

Report

{report}

"""

        response = provider.generate(prompt)

        return json.loads(response)