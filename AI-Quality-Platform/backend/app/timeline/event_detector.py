class EventDetector:

    KEYWORDS = {

        "FATAL EXCEPTION": "Application Crash",

        "ANR": "Application Not Responding",

        "CameraService": "Camera Event",

        "ActivityManager": "Activity Event",

        "OutOfMemoryError": "Memory Issue",

        "lowmemory": "Low Memory",

        "binder": "Binder Communication",

        "Bluetooth": "Bluetooth",

        "Wifi": "WiFi",

        "PackageManager": "Package Installation",

        "Battery": "Battery Event",

        "Thermal": "Thermal Event",
    }

    @staticmethod
    def detect(message):

        for keyword, event in EventDetector.KEYWORDS.items():

            if keyword.lower() in message.lower():

                return event

        return "General Log"