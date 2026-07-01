import re
from pathlib import Path

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}\.\d+)\s+"
    r"(?P<pid>\d+)\s+"
    r"(?P<tid>\d+)\s+"
    r"(?P<level>[VDIWEF])\s+"
    r"(?P<tag>.*?):\s"
    r"(?P<message>.*)$"
)


class LogParser:

    @staticmethod
    def parse_line(line: str):

        match = LOG_PATTERN.match(line)

        if not match:
            return None

        return match.groupdict()

    @staticmethod
    def parse_file(file_path: Path):

        logs = []

        with open(file_path, encoding="utf-8", errors="ignore") as file:

            for line in file:

                item = LogParser.parse_line(line)

                if item:
                    logs.append(item)

        return logs