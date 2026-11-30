# Cisco Two-Building Home Lab Network Automation

A hands-on Cisco networking home lab focused on building a two-building network and learning Python-based network automation with Netmiko.

## Project overview

The lab is planned around two Layer 3 distribution switches, two Layer 2 access switches, and a router. The Python scripts organize the device inventory, connect to Cisco IOS devices over SSH, and create the department VLANs on each building's switches.

## Planned topology

- Building 1: Layer 3 distribution switch (B1-DIST1) and Layer 2 access switch (B1-ACC1).
- Building 2: Layer 3 distribution switch (B2-DIST2) and Layer 2 access switch (B2-ACC1).
- Routing: a Cisco router (ROUTER1) connecting the building networks.

## Device inventory

| Device | Role | Management IP |
|---|---|---|
| B1-DIST1 | Building 1 Layer 3 distribution switch | 10.10.99.11 |
| B2-DIST2 | Building 2 Layer 3 distribution switch | 10.10.99.12 |
| B1-ACC1 | Building 1 Layer 2 access switch | 10.10.99.13 |
| B2-ACC1 | Building 2 Layer 2 access switch | 10.10.99.14 |
| ROUTER1 | Router | 10.10.99.1 |

These are the planned management addresses recorded for the project. Confirm that they match the actual IP addresses configured on your devices before running the scripts. The values in `Devices.py` are connection destinations; the scripts do not assign these management IP addresses.

## VLAN plan

### Building 1

| VLAN ID | Department |
|---:|---|
| 10 | Software Engineering |
| 11 | Security Engineering |
| 12 | Network Engineering |

### Building 2

| VLAN ID | Department |
|---:|---|
| 20 | Human Resources |
| 21 | Management |
| 22 | Administration |

The VLAN script creates the corresponding building's VLANs on both that building's Layer 3 distribution switch and Layer 2 access switch.

## Repository files

| File | Purpose |
|---|---|
| `Devices.py` | Stores device names, management IPs, and VLAN dictionaries. |
| `configure_vlan.py` | Connects to the four switches and creates/saves the planned VLANs. |
| `connect.py` | Tests SSH connectivity and displays each device prompt without changing configuration. |
| `requirements.txt` | Lists the Python dependencies. |

## Setup

1. Install Python 3.
2. Clone this repository.
3. Create and activate a virtual environment (recommended).
4. Install Netmiko:

```bash
python -m pip install -r requirements.txt
```

5. Confirm that the management IP addresses in `Devices.py` match your actual devices.
6. Confirm SSH is enabled and your computer can reach the devices.
7. Have your SSH username and password ready. The scripts prompt for credentials when they run, so passwords are not stored in `Devices.py` or committed to GitHub.

## Run the scripts

### 1. Test SSH connectivity

```bash
python connect.py
```

Enter your SSH username and password when prompted. The script connects to the four switches and router, displays each prompt, and disconnects. It does not make configuration changes.

### 2. Create VLANs on the switches

```bash
python configure_vlan.py
```

The script asks you to type `CONFIGURE` before making changes. It then prompts for your SSH username, SSH password, and enable secret (press Enter if no enable secret is configured).

It creates these VLANs:

- On B1-DIST1 and B1-ACC1: VLANs 10, 11, and 12.
- On B2-DIST2 and B2-ACC1: VLANs 20, 21, and 22.

After sending the VLAN commands, it saves each switch's configuration to startup configuration.

## Current scope and next steps

The VLAN automation currently creates VLAN IDs and names. It does not configure management IP addresses, routed interfaces, SVIs, access ports, trunk ports, routing, or inter-VLAN routing. Those require additional interface and addressing details and will be added as separate steps.

The router is included in the device inventory and SSH connectivity test, but this VLAN-creation script does not configure the router.

## Safety and testing

- Verify device names, IP addresses, credentials, and VLAN assignments before running the configuration script.
- Test connectivity with `python connect.py` first.
- Run configuration automation only against your home lab devices.
- The VLAN script changes the running configuration and saves it to startup configuration on each switch it successfully configures.
- Never commit passwords, enable secrets, SSH keys, or API tokens.

## Skills practiced

Cisco IOS • VLANs • Layer 2 and Layer 3 switching • Routing • Python • Netmiko • SSH • Network automation
