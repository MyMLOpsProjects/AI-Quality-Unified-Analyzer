def build_crash_prompt(logs):

    text = "\n".join(
        f"[{x.level}] {x.tag}: {x.message}"
        for x in logs
    )

    return f"""
You are a Senior Android Crash Investigation Engineer.

Analyze these logs.

Focus ONLY on crashes.

Ignore warnings.

Ignore info logs.

Logs

{text}
"""