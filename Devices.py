# Proposed management addressing for the Cisco home lab.
# This uses one /24 management subnet for all five devices.
# Verify the physical topology and gateway design before applying.

MANAGEMENT_SUBNET_MASK = "255.255.255.0"
MANAGEMENT_PREFIX_LENGTH = 24
MANAGEMENT_NETWORK = "10.10.99.0"

device_setup = {
    "B1-DIST1": {
        "role": "layer3",
        "management_ip": "10.10.99.11",
        "subnet_mask": MANAGEMENT_SUBNET_MASK,
    },
    "B2-DIST2": {
        "role": "layer3",
        "management_ip": "10.10.99.12",
        "subnet_mask": MANAGEMENT_SUBNET_MASK,
    },
    "B1-ACC1": {
        "role": "layer2",
        "management_ip": "10.10.99.13",
        "subnet_mask": MANAGEMENT_SUBNET_MASK,
        "default_gateway": "10.10.99.11",
    },
    "B2-ACC1": {
        "role": "layer2",
        "management_ip": "10.10.99.14",
        "subnet_mask": MANAGEMENT_SUBNET_MASK,
        "default_gateway": "10.10.99.12",
    },
    "ROUTER1": {
        "role": "router",
        "management_ip": "10.10.99.1",
        "subnet_mask": MANAGEMENT_SUBNET_MASK,
        # Confirm the actual router port connected to the management subnet.
        "management_interface": "GigabitEthernet0/0",
    },
}

# SSH inventories used after initial console setup.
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
