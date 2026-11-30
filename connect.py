from netmiko import ConnectHandler
import Devices


def connect_to_devices(device_inventory):
    """Connect to each device in an inventory and show its prompt.

    This is an initial connectivity test only. It does not change
    the device configuration.
    """
    for device_name, device in device_inventory.items():
        connection = None
        try:
            print(f"Connecting to {device_name} ({device['host']})...")
            connection = ConnectHandler(**device)
            print(f"Connected to {device_name}.")
            print(connection.find_prompt())
        except Exception as error:
            print(f"Could not connect to {device_name}: {error}")
        finally:
            if connection is not None:
                connection.disconnect()
                print(f"Disconnected from {device_name}.")


if __name__ == "__main__":
    connect_to_devices(Devices.switches)
    connect_to_devices(Devices.routers)
