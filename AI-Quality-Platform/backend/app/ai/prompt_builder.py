import json


class PromptBuilder:

    @staticmethod
    def build(logs):

        log_text = "\n".join(
            f"[{log.level}] {log.tag}: {log.message}"
            for log in logs
        )

        return f"""
You are a Senior Android QA Engineer.

Analyze the Android logs.

Return ONLY valid JSON.

Format:

{{
    "summary":"",
    "severity":"",
    "root_cause":"",
    "recommendations":[
    ],
    "confidence":0.95
}}

Logs

{log_text}
"""