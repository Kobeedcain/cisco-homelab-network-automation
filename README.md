# Cisco Two-Building Home Lab Network Automation

A hands-on Cisco networking home lab focused on building a two-building network and learning Python-based network automation with Netmiko.

## Project overview

The lab is planned around two Layer 3 distribution switches, two Layer 2 access switches, and a router. The Python scripts are being developed to organize device information, connect to Cisco IOS devices over SSH, and automate repeatable configuration tasks.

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

These are the current planned labels and management addresses from the project notes. Confirm they match the actual device configurations before running the scripts.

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

## Repository files

| File | Purpose |
|---|---|
| `Devices.py` | Stores the device inventory and VLAN dictionaries. |
| `configure_vlan.py` | Stores the VLAN plan and prints the VLANs for each building. |
| `connect.py` | Performs a basic Netmiko SSH connection test and displays the device prompt. |
| `requirements.txt` | Lists the Python dependencies. |

## Setup

1. Install Python 3.
2. Clone this repository.
3. Create and activate a virtual environment (recommended).
4. Install Netmiko:

```bash
python -m pip install -r requirements.txt
```

5. In your local `Devices.py`, replace the username and password placeholders with your lab credentials. Do not commit real credentials to GitHub.
6. Confirm SSH is enabled on the Cisco devices and that your computer can reach their management IP addresses.

## Run the current scripts

Print the VLAN plan:

```bash
python configure_vlan.py
```

Test SSH connectivity to the switches and router:

```bash
python connect.py
```

The connectivity script does not make configuration changes. It connects, displays the prompt, and disconnects.

## Current status

This is a work in progress. The initial inventory, VLAN definitions, and SSH connectivity test are in place. The next development steps are to verify connectivity on the physical devices, then build and test VLAN configuration automation one device at a time.

## Safety and testing

- Never commit passwords, enable secrets, SSH keys, or API tokens.
- Keep real credentials in a local-only file or environment variables.
- Test on one lab device before running commands across multiple devices.
- Verify device names, IP addresses, ports, and VLAN assignments before applying configurations.
- Back up device configurations before making changes.

## Skills practiced

Cisco IOS • VLANs • Layer 2 and Layer 3 switching • Routing • Python • Netmiko • SSH • Network automation
