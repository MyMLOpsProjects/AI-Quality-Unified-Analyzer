import subprocess


class ADBService:

    @staticmethod
    def execute(command: list[str]) -> str:
        """
        Execute adb command and return output.
        """
        try:

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )

            return result.stdout.strip()

        except subprocess.CalledProcessError as ex:
            return str(ex)

    @staticmethod
    def get_connected_devices():

        output = ADBService.execute(
            ["adb", "devices"]
        )

        devices = []

        for line in output.splitlines()[1:]:

            if "\tdevice" in line:

                serial = line.split()[0]

                devices.append(serial)

        return devices

    @staticmethod
    def shell(serial: str, command: str):

        return ADBService.execute(
            [
                "adb",
                "-s",
                serial,
                "shell",
                command
            ]
        )        

    @staticmethod
    def get_model(serial):

        return ADBService.shell(
            serial,
            "getprop ro.product.model"
        )


    @staticmethod
    def get_manufacturer(serial):

        return ADBService.shell(
            serial,
            "getprop ro.product.manufacturer"
        )


    @staticmethod
    def get_android_version(serial):

        return ADBService.shell(
            serial,
            "getprop ro.build.version.release"
        )


    @staticmethod
    def get_sdk(serial):

        return ADBService.shell(
            serial,
            "getprop ro.build.version.sdk"
        )

    @staticmethod
    def get_battery(serial):

        output = ADBService.shell(
            serial,
            "dumpsys battery"
        )

        for line in output.splitlines():

            line = line.strip()

            if line.startswith("level:"):

                return int(
                    line.split(":")[1].strip()
                )

        return None

    @staticmethod
    def get_device_info(serial):

        return {

            "serial": serial,

            "manufacturer":
                ADBService.get_manufacturer(serial),

            "model":
                ADBService.get_model(serial),

            "android_version":
                ADBService.get_android_version(serial),

            "sdk":
                ADBService.get_sdk(serial),

            "battery":
                ADBService.get_battery(serial)

        }