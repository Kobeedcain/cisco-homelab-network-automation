# Proposed device setup plan for the Cisco home lab.
# Confirm these IP addresses, gateways, and interface names before use.

device_setup = {
    "B1-DIST1": {
        "device_type": "cisco_ios",
        "role": "layer3",
        "management_ip": "10.10.99.11",
    },
    "B2-DIST2": {
        "device_type": "cisco_ios",
        "role": "layer3",
        "management_ip": "10.10.99.12",
    },
    "B1-ACC1": {
        "device_type": "cisco_ios",
        "role": "layer2",
        "management_ip": "10.10.99.13",
        "default_gateway": "10.10.99.11",
    },
    "B2-ACC1": {
        "device_type": "cisco_ios",
        "role": "layer2",
        "management_ip": "10.10.99.14",
        "default_gateway": "10.10.99.12",
    },
    "ROUTER1": {
        "device_type": "cisco_ios",
        "role": "router",
        "management_ip": "10.10.99.1",
        # Replace with the actual router interface connected to the management network.
        "management_interface": "GigabitEthernet0/0",
    },
}

# SSH inventories used by connect.py and configure_vlan.py after console setup.
switches = {
    name: {"device_type": "cisco_ios", "host": settings["management_ip"]}
    for name, settings in device_setup.items()
    if settings["role"] in ("layer2", "layer3")
}

routers = {
    name: {"device_type": "cisco_ios", "host": settings["management_ip"]}
    for name, settings in device_setup.items()
    if settings["role"] == "router"
}

building1_vlans = {
    10: "SOFTWARE_ENGINEERING",
    11: "SECURITY_ENGINEERING",
    12: "NETWORK_ENGINEERING",
}

building2_vlans = {
    20: "HUMAN_RESOURCES",
    21: "MANAGEMENT",
    22: "ADMINISTRATION",
}

building1_switches = {
    "B1-DIST1": switches["B1-DIST1"],
    "B1-ACC1": switches["B1-ACC1"],
}

building2_switches = {
    "B2-DIST2": switches["B2-DIST2"],
    "B2-ACC1": switches["B2-ACC1"],
}
