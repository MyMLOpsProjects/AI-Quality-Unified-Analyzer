from pathlib import Path
from datetime import datetime
import subprocess


class EvidenceCollector:

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    BASE_DIR = PROJECT_ROOT / "evidence"

    BASE_DIR.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def create_session():

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        session_dir = EvidenceCollector.BASE_DIR / timestamp

        session_dir.mkdir(parents=True, exist_ok=True)

        return session_dir

    @staticmethod
    def run(serial, command, output_file, session):

        outfile = session / output_file

        with open(outfile, "w") as file:
            result = subprocess.run(
                [
                    "adb",
                    "-s",
                    serial,
                    "shell",
                    *command.split(),
                ],
                stdout=file,
                stderr=subprocess.PIPE,
                text=True,
            )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        return outfile

    @staticmethod
    def battery(serial, session):
        return EvidenceCollector.run(
            serial,
            "dumpsys battery",
            "battery.txt",
            session,
        )

    @staticmethod
    def memory(serial,session):
        return EvidenceCollector.run(
            serial,
            "dumpsys meminfo",
            "meminfo.txt",
            session,
        )

    @staticmethod
    def cpu(serial,session):
        return EvidenceCollector.run(
            serial,
            "dumpsys cpuinfo",
            "cpuinfo.txt",
            session,
        )

    @staticmethod
    def activity(serial,session):
        return EvidenceCollector.run(
            serial,
            "dumpsys activity",
            "activity.txt",
            session,
        )

    @staticmethod
    def properties(serial,session):
        return EvidenceCollector.run(
            serial,
            "getprop",
            "properties.txt",
            session,
        )