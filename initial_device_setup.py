from netmiko import ConnectHandler
import Devices
import devices_local


def configure_device(device_name, device, management_ip, default_gateway=None):
    """Configure management addressing and SSH over the local console."""

    connection = None

    try:
        print(f"\nConnecting to {device_name} through the console...")
        connection_details = device.copy()
        connection_details.update(devices_local.console_settings)

        connection = ConnectHandler(**connection_details)
        connection.enable()

        # Create a local SSH user and enable SSH access.
        commands = [
            f"hostname {device_name}",
            "ip domain-name homelab.local",
            f"username {devices_local.ssh_username} privilege 15 secret {devices_local.ssh_password}",
            "ip ssh version 2",
        ]

        if device["role"] in ("layer2", "layer3"):
            commands.extend([
                "vlan 99",
                "name MANAGEMENT",
                "interface vlan 99",
                f"ip address {management_ip} 255.255.255.0",
                "no shutdown",
                "exit",
            ])

            if device["role"] == "layer2" and default_gateway:
                commands.append(f"ip default-gateway {default_gateway}")

        elif device["role"] == "router":
            # Confirm this interface name against the actual router first.
            commands.extend([
                f"interface {device['management_interface']}",
                f"ip address {management_ip} 255.255.255.0",
                "no shutdown",
                "exit",
            ])

        commands.extend([
            "crypto key generate rsa modulus 2048",
            "line vty 0 4",
            "login local",
            "transport input ssh",
            "end",
        ])

        print(f"Applying management settings to {device_name}...")
        print(connection.send_config_set(commands))
        print(connection.save_config())
        print(f"{device_name}: setup commands applied.")

    except Exception as error:
        print(f"{device_name}: setup failed: {error}")

    finally:
        if connection is not None:
            connection.disconnect()
            print(f"Disconnected from {device_name}.")


if __name__ == "__main__":
    print("This script configures the devices over their local serial console.")
    print("Run this with one device connected at a time.")
    print("Verify the router interface and management VLAN cabling before continuing.")

    confirmation = input("\nType CONFIGURE to continue: ")

    if confirmation == "CONFIGURE":
        for device_name, device in Devices.device_setup.items():
            configure_device(
                device_name,
                device,
                device["management_ip"],
                device.get("default_gateway"),
            )
    else:
        print("No changes were made.")
