from netmiko import ConnectHandler
import Devices
import devices_local


def connect_to_devices(device_inventory):
    """Test SSH connectivity to each device, then disconnect."""

    for device_name, device in device_inventory.items():
        connection = None

        try:
            print(f"Connecting to {device_name} ({device['host']})...")

            # Copy the device details, then add credentials from the local file.
            connection_details = device.copy()
            connection_details.update(devices_local.credentials)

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
    connect_to_devices(Devices.switches)
    connect_to_devices(Devices.routers)
