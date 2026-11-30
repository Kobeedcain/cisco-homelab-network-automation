from netmiko import ConnectHandler
import Devices
import devices_local


def configure_device(device_name, device):
    """Apply initial management and SSH settings to one device over serial."""

    connection = None

    try:
        print(f"\nOpening the local console for {device_name}...")

        connection_details = {
            "device_type": "cisco_ios_serial",
            "serial_settings": devices_local.serial_settings,
            "fast_cli": False,
        }

        # Optional credentials if the console line itself requires login.
        connection_details.update(devices_local.console_login)

        # Netmiko uses this secret if it needs to enter privileged EXEC mode.
        if devices_local.enable_secret:
            connection_details["secret"] = devices_local.enable_secret

        connection = ConnectHandler(**connection_details)

        prompt = connection.find_prompt()
        if prompt.strip().endswith(">"):
            if not devices_local.enable_secret:
                raise RuntimeError(
                    "The device is at user EXEC mode (>). Add its enable password "
                    "to devices_local.enable_secret, then run this script again."
                )
            connection.enable()
        elif not prompt.strip().endswith("#"):
            raise RuntimeError(
                f"Unexpected device prompt: {prompt!r}. Check the console session."
            )

        commands = [
            f"hostname {device_name}",
            "ip domain-name homelab.local",
            (
                f"username {devices_local.ssh_username} "
                f"privilege 15 secret {devices_local.ssh_password}"
            ),
        ]

        if device["role"] in ("layer2", "layer3"):
            commands.extend([
                "vlan 99",
                "name MANAGEMENT",
                "interface vlan 99",
                f"ip address {device['management_ip']} 255.255.255.0",
                "no shutdown",
                "exit",
            ])

            if device["role"] == "layer2":
                commands.append(f"ip default-gateway {device['default_gateway']}")
            else:
                commands.append("ip routing")

        elif device["role"] == "router":
            # This must be the router interface physically connected to the
            # same management subnet as the switches.
            commands.extend([
                f"interface {device['management_interface']}",
                f"ip address {device['management_ip']} 255.255.255.0",
                "no shutdown",
                "exit",
            ])

        # Check whether an RSA key already exists to avoid overwriting one.
        key_output = connection.send_command("show crypto key mypubkey rsa")
        if "key name:" not in key_output.lower():
            commands.append("crypto key generate rsa modulus 2048")

        commands.extend([
            "ip ssh version 2",
            "line vty 0 4",
            "login local",
            "transport input ssh",
            "end",
        ])

        print(f"Applying the management IP and SSH settings to {device_name}...")
        print(connection.send_config_set(commands))
        print(connection.save_config())

        print("\nChecking interface IP addresses:")
        print(connection.send_command("show ip interface brief"))

        print(f"\n{device_name}: initial setup commands completed.")

    except Exception as error:
        print(f"{device_name}: setup failed: {error}")

    finally:
        if connection is not None:
            connection.disconnect()
            print(f"Disconnected from {device_name}.")


if __name__ == "__main__":
    device_names = list(Devices.device_setup.keys())

    print("Choose the device that is currently connected to your console cable:")
    for device_name in device_names:
        print(f" - {device_name}")

    selected_device = input("\nEnter the exact device name: ").strip().upper()

    if selected_device not in Devices.device_setup:
        print("Device name not recognized. No configuration was changed.")
    else:
        print(f"\nSelected device: {selected_device}")
        print("Make sure this is the device physically connected to your console cable.")
        confirmation = input("Type CONFIGURE to continue: ")

        if confirmation == "CONFIGURE":
            configure_device(
                selected_device,
                Devices.device_setup[selected_device],
            )
        else:
            print("No changes were made.")
