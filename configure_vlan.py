import getpass

from netmiko import ConnectHandler
import Devices


def configure_switches(device_inventory, vlan_inventory, building_name, credentials):
    """Create the VLANs for one building on each listed switch."""

    for switch_name, device in device_inventory.items():
        connection = None

        try:
            print(f"\nConnecting to {switch_name} ({device['host']})...")

            # Add the credentials at run time; they are not stored in Devices.py.
            connection_details = device.copy()
            connection_details.update(credentials)

            connection = ConnectHandler(**connection_details)
            connection.enable()

            # Build the Cisco IOS commands from the VLAN dictionary.
            commands = []

            for vlan_id, vlan_name in vlan_inventory.items():
                commands.append(f"vlan {vlan_id}")
                commands.append(f"name {vlan_name}")

            print(f"Applying {building_name} VLANs to {switch_name}...")
            output = connection.send_config_set(commands)
            print(output)

            # Save the running configuration to startup configuration.
            save_output = connection.save_config()
            print(save_output)

            print(f"{switch_name}: VLAN configuration completed.")

        except Exception as error:
            print(f"{switch_name}: configuration failed: {error}")

        finally:
            if connection is not None:
                connection.disconnect()
                print(f"Disconnected from {switch_name}.")


if __name__ == "__main__":
    print("This script will create the planned VLANs on the four switches.")
    print("It will also save each switch configuration.")
    print("It does not configure IP addresses, switch ports, trunks, or routing.")

    confirmation = input("\nType CONFIGURE to continue: ")

    if confirmation == "CONFIGURE":
        username = input("SSH username: ")
        password = getpass.getpass("SSH password: ")
        enable_secret = getpass.getpass(
            "Enable secret (press Enter if none is configured): "
        )

        credentials = {
            "username": username,
            "password": password,
        }

        if enable_secret:
            credentials["secret"] = enable_secret

        configure_switches(
            Devices.building1_switches,
            Devices.building1_vlans,
            "Building 1",
            credentials,
        )

        configure_switches(
            Devices.building2_switches,
            Devices.building2_vlans,
            "Building 2",
            credentials,
        )

        print("\nVLAN configuration process finished. Review the output above.")
    else:
        print("No changes were made.")
