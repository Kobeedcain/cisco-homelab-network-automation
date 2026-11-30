from netmiko import ConnectHandler
import Devices
import devices_local


def configure_switches(device_inventory, vlan_inventory, building_name):
    """Create the VLANs for one building on each listed switch."""

    for switch_name, device in device_inventory.items():
        connection = None

        try:
            print(f"\nConnecting to {switch_name} ({device['host']})...")

            # Copy the device details, then add credentials from the local file.
            connection_details = device.copy()
            connection_details.update(devices_local.credentials)

            connection = ConnectHandler(**connection_details)

            # Enter enable mode only when an enable secret is provided.
            if devices_local.credentials.get("secret"):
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
        configure_switches(
            Devices.building1_switches,
            Devices.building1_vlans,
            "Building 1",
        )

        configure_switches(
            Devices.building2_switches,
            Devices.building2_vlans,
            "Building 2",
        )

        print("\nVLAN configuration process finished. Review the output above.")
    else:
        print("No changes were made.")
