from datetime import datetime


class IDGenerator:

    @staticmethod
    def investigation_id():

        now = datetime.now()

        return now.strftime(
            "INV-%Y%m%d-%H%M%S"
        )