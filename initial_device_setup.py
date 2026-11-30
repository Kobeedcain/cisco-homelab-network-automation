from netmiko import ConnectHandler
import Devices
import devices_local


def configure_device(device_name, device):
    """Apply initial management and SSH settings to one device over serial."""

    connection = None

    # Support the earlier local credentials-only file while allowing serial
    # and console-login settings to be added as needed.
    old_credentials = getattr(devices_local, "credentials", {})
    serial_settings = getattr(
        devices_local,
        "serial_settings",
        {"port": "COM3", "baudrate": 9600, "timeout": 10},
    )
    console_login = getattr(devices_local, "console_login", {})
    ssh_username = getattr(
        devices_local, "ssh_username",
        old_credentials.get("username", ""),
    )
    ssh_password = getattr(
        devices_local, "ssh_password",
        old_credentials.get("password", ""),
    )
    enable_secret = getattr(
        devices_local, "enable_secret",
        old_credentials.get("secret", ""),
    )

    if not ssh_username or not ssh_password:
        print(
            "Add ssh_username and ssh_password to devices_local.py "
            "(or provide them in its credentials dictionary)."
        )
        return

    try:
        print(f"\nOpening the local console for {device_name}...")

        connection_details = {
            "device_type": "cisco_ios_serial",
            "serial_settings": serial_settings,
            "fast_cli": False,
        }
        connection_details.update(console_login)

        if enable_secret:
            connection_details["secret"] = enable_secret

        connection = ConnectHandler(**connection_details)

        prompt = connection.find_prompt()
        if prompt.strip().endswith(">"):
            # This also works when the device has no enable password.
            connection.enable()
            prompt = connection.find_prompt()

        if not prompt.strip().endswith("#"):
            raise RuntimeError(
                f"Could not reach privileged EXEC mode. Current prompt: {prompt!r}. "
                "Check the console login and enable password."
            )

        commands = [
            f"hostname {device_name}",
            "ip domain-name homelab.local",
            f"username {ssh_username} privilege 15 secret {ssh_password}",
        ]

        if device["role"] in ("layer2", "layer3"):
            commands.extend([
                "vlan 99",
                "name MANAGEMENT",
                "interface vlan 99",
                f"ip address {device['management_ip']} {device['subnet_mask']}",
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
                f"ip address {device['management_ip']} {device['subnet_mask']}",
                "no shutdown",
                "exit",
            ])

        # Do not regenerate RSA keys if the device already has a key pair.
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
