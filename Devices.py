# Device inventory for the Cisco home lab.
# Keep real credentials local. Never commit passwords to GitHub.

# Replace the username/password/enable-secret placeholders in your LOCAL copy.
# The host values are planned management IPs; verify they match your lab.
switches = {
    "B1-DIST1": {
        "device_type": "cisco_ios",
        "host": "10.10.99.11",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
    "B2-DIST2": {
        "device_type": "cisco_ios",
        "host": "10.10.99.12",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
    "B1-ACC1": {
        "device_type": "cisco_ios",
        "host": "10.10.99.13",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
    "B2-ACC1": {
        "device_type": "cisco_ios",
        "host": "10.10.99.14",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
}

routers = {
    "ROUTER1": {
        "device_type": "cisco_ios",
        "host": "10.10.99.1",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
}

# Department VLANs grouped by building.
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

# Both switches in each building receive that building's VLANs.
building1_switches = {
    "B1-DIST1": switches["B1-DIST1"],
    "B1-ACC1": switches["B1-ACC1"],
}

building2_switches = {
    "B2-DIST2": switches["B2-DIST2"],
    "B2-ACC1": switches["B2-ACC1"],
}
