import subprocess
from pathlib import Path


class LogCollector:

    LOG_DIR = Path("sample_logs")

    LOG_DIR.mkdir(exist_ok=True)

    @staticmethod
    def collect(serial):

        outfile = LogCollector.LOG_DIR / "logcat.txt"

        with open(outfile, "w") as file:

            subprocess.run(
                [
                    "adb",
                    "-s",
                    serial,
                    "logcat",
                    "-d",
                    "-v",
                    "threadtime"
                ],
                stdout=file,
                text=True,
            )

        return outfile