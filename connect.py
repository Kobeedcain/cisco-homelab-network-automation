import getpass

from netmiko import ConnectHandler
import Devices


def connect_to_devices(device_inventory, credentials):
    """Connect to each device in an inventory, show its prompt, and disconnect.

    This is a connectivity test only. It does not change device configuration.
    """
    for device_name, device in device_inventory.items():
        connection = None

        try:
            print(f"Connecting to {device_name} ({device['host']})...")

            connection_details = device.copy()
            connection_details.update(credentials)

            connection = ConnectHandler(**connection_details)
            print(f"Connected to {device_name}.")
            print(f"Device prompt: {connection.find_prompt()}")

        except Exception as error:
            print(f"Could not connect to {device_name}: {error}")

        finally:
            if connection is not None:
                connection.disconnect()
                print(f"Disconnected from {device_name}.")


if __name__ == "__main__":
    username = input("SSH username: ")
    password = getpass.getpass("SSH password: ")

    credentials = {
        "username": username,
        "password": password,
    }

    connect_to_devices(Devices.switches, credentials)
    connect_to_devices(Devices.routers, credentials)
