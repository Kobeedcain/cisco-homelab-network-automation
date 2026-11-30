# Cisco Two-Building Home Lab Network Automation

This project configures a two-building Cisco home lab through local serial console connections, then uses Python and Netmiko for SSH-based automation.

## Planned devices and management addresses

| Device | Role | Planned management address |
|---|---|---|
| B1-DIST1 | Building 1 Layer 3 switch | 10.10.99.11/24 |
| B2-DIST2 | Building 2 Layer 3 switch | 10.10.99.12/24 |
| B1-ACC1 | Building 1 Layer 2 switch | 10.10.99.13/24 |
| B2-ACC1 | Building 2 Layer 2 switch | 10.10.99.14/24 |
| ROUTER1 | Router | 10.10.99.1/24 |

These addresses are a proposed plan, not confirmed settings. Check for conflicts and verify the subnet, topology, interface names, and routing design before applying them.

## VLAN plan

Building 1:
- VLAN 10: SOFTWARE_ENGINEERING
- VLAN 11: SECURITY_ENGINEERING
- VLAN 12: NETWORK_ENGINEERING

Building 2:
- VLAN 20: HUMAN_RESOURCES
- VLAN 21: MANAGEMENT
- VLAN 22: ADMINISTRATION

Management VLAN: VLAN 99.

## Files

- `Devices.py`: device roles, management IP plan, and VLAN dictionaries.
- `devices_local.py`: local serial console settings and SSH credentials; do not commit.
- `initial_device_setup.py`: first-time console setup for hostname, management IP, and SSH.
- `connect.py`: SSH connectivity test after initial setup.
- `configure_vlan.py`: creates the planned departmental VLANs on the switches.
- `requirements.txt`: Python dependencies.

## Local setup

Install Netmiko:

```bash
python -m pip install -r requirements.txt
```

Create a local file named `devices_local.py` in the same directory:

```python
console_settings = {
    "port": "COM3",       # Replace with the COM port shown in Device Manager.
    "baudrate": 9600,
    "timeout": 10,
}

ssh_username = "YOUR_SSH_USERNAME"
ssh_password = "YOUR_SSH_PASSWORD"

credentials = {
    "username": ssh_username,
    "password": ssh_password,
    # "secret": "YOUR_ENABLE_SECRET",  # Include if the devices use an enable secret.
}
```

This file is excluded by `.gitignore`. Keep your actual credentials out of GitHub. Use the correct serial port for the console cable and confirm the device console speed.

## First-time setup over console

Connect one device at a time by console. Before running the setup script:
- Confirm that the serial port and baud rate are correct.
- Confirm the IP addresses are unused and match your design.
- Confirm the router interface name. The sample value in `Devices.py` is only a placeholder.
- Ensure VLAN 99 has an active Layer 2 path so the switch management SVIs can come up.
- Confirm the Layer 2 switches' default gateways are correct for your actual management network.

Run:

```bash
python initial_device_setup.py
```

The script connects through a serial console and applies the setup to each device in the inventory. The console device's local serial port is shared, so the script assumes that the device currently connected is the device being configured. For a safe first run, connect one device at a time and temporarily keep only that device in `Devices.device_setup`, or adjust the script to select a single device. Do not run it with one cable attached while multiple devices are in the loop.

The script configures a VLAN 99 SVI on the switches and a physical interface on ROUTER1. It creates local SSH user access and enables SSH on the devices.

## Verify SSH

After the IP addressing and management path are working, run:

```bash
python connect.py
```

## Configure departmental VLANs

After the SSH test works, run:

```bash
python configure_vlan.py
```

Type `CONFIGURE` to proceed. It creates the Building 1 VLANs on both Building 1 switches and the Building 2 VLANs on both Building 2 switches, then saves each configuration.

## Important limitations

- A switch SVI can remain down until VLAN 99 exists and an active port in that VLAN is up.
- The two distribution switch gateway addresses listed for the access switches are assumptions. Confirm the routing and management VLAN design.
- The router interface name and connection to the management network must be confirmed on the actual router.
- This initial script does not configure switch uplink trunks, routed links, VLAN 10-12/20-22 gateway interfaces, inter-VLAN routing, or DHCP.
- Cisco IOS models and versions can differ; verify the commands on your devices before applying.

Only run configuration scripts on your own lab devices. Test with one device first and inspect the result before moving on.
