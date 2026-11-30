# Cisco Two-Building Home Lab Network Automation

This project configures a two-building Cisco home lab through local serial console connections, then uses Python and Netmiko for SSH-based automation.

## Devices and proposed management IPs

| Device | Role | Planned management IP |
|---|---|---|
| B1-DIST1 | Building 1 Layer 3 switch | 10.10.99.11/24 |
| B2-DIST2 | Building 2 Layer 3 switch | 10.10.99.12/24 |
| B1-ACC1 | Building 1 Layer 2 switch | 10.10.99.13/24 |
| B2-ACC1 | Building 2 Layer 2 switch | 10.10.99.14/24 |
| ROUTER1 | Router | 10.10.99.1/24 |

These are proposed values from the project plan, not verified device settings. The script assumes that all five management addresses belong to one reachable 10.10.99.0/24 management network. That assumption must match the actual cabling and Layer 2/Layer 3 design. If the buildings are separate routed networks, use separate management subnets and update `Devices.py` before configuring the devices.

For ROUTER1, `GigabitEthernet0/0` is only a placeholder. Confirm the correct physical port and ensure it is connected to the same management subnet before running setup on the router.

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

- `Devices.py`: device roles, proposed management addresses, default gateways, and VLAN dictionaries.
- `devices_local.py`: local serial settings and credentials. This file is ignored by Git and must remain local.
- `initial_device_setup.py`: first-time console setup for one selected device at a time.
- `connect.py`: SSH connectivity test after initial setup.
- `configure_vlan.py`: creates and saves the planned departmental VLANs on the switches.
- `requirements.txt`: Python dependencies.

## Local setup

Install the requirements:

```bash
python -m pip install -r requirements.txt
```

Create `devices_local.py` in the same folder as `Devices.py`:

```python
serial_settings = {
    "port": "COM3",       # Replace with the port shown in Windows Device Manager.
    "baudrate": 9600,
    "timeout": 10,
}

# Leave empty if the console does not ask for a username/password.
console_login = {}

ssh_username = "YOUR_SSH_USERNAME"
ssh_password = "YOUR_SSH_PASSWORD"

# Use None if there is no enable password. Otherwise set the enable password.
enable_secret = None

credentials = {
    "username": ssh_username,
    "password": ssh_password,
}
if enable_secret:
    credentials["secret"] = enable_secret
```

Netmiko's serial connection uses the `cisco_ios_serial` device type and serial settings. The standard Cisco console speed is often 9600 baud, but verify your device settings. Do not commit `devices_local.py` or real passwords to GitHub.

## First-time setup through the console

Connect the console cable to one device. Find its COM port in Windows Device Manager. If the device is new, complete or exit any initial setup dialog and get to the Cisco CLI prompt.

Run:

```bash
python initial_device_setup.py
```

The script lists all five devices. Enter the exact name of the device currently attached to the console cable. It configures only that selected device, then exits. Move the console cable to the next device and run the script again. Repeat for B1-DIST1, B2-DIST2, B1-ACC1, B2-ACC1, and ROUTER1.

The script configures:
- Hostname and local SSH username.
- VLAN 99 management SVI and IP address on the four switches.
- Default gateway on each Layer 2 access switch.
- `ip routing` on each Layer 3 distribution switch.
- A management IP on the configured physical interface of ROUTER1.
- RSA keys if none are detected, and SSH access on the VTY lines.

The management IP configuration does not configure access ports, trunk ports, router-on-a-stick, routed uplinks, or inter-VLAN routing. VLAN 99 must have an active path between your computer and the device for SSH connectivity to work. The access switches' management SVIs also require VLAN 99 to be active on an appropriate connected port/uplink.

## Test SSH

After the console setup and cabling are complete, run:

```bash
python connect.py
```

This script tests the IP-based SSH connections. It does not make configuration changes.

## Configure departmental VLANs

After SSH connectivity works, run:

```bash
python configure_vlan.py
```

Type `CONFIGURE` when prompted. It creates VLANs 10-12 on both Building 1 switches and VLANs 20-22 on both Building 2 switches, then saves each switch's configuration.

## Important checks before running

- Confirm the management subnet design. The proposed IP plan assumes all devices are in the same 10.10.99.0/24 management subnet.
- Confirm ROUTER1's actual interface name. Check with `show ip interface brief` from its console.
- Confirm each access switch's default gateway is the correct Layer 3 address for its management VLAN.
- Confirm VLAN 99 is carried across the required switch links and that an SVI can come up.
- If the router and buildings are connected using separate routed links, do not use this shared management-subnet plan unchanged. Plan separate subnets and router interface addresses first.
- Test one device at a time and inspect the output before configuring the next device.

Only run configuration scripts on your own lab devices.
