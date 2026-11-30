# VLAN plan for each building.
# This file currently stores the VLAN definitions; it does not connect
# to devices or apply configuration yet.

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


def display_vlans():
    """Print the VLANs planned for each building."""
    print("Building 1 VLANs:")
    for vlan_id, vlan_name in building1_vlans.items():
        print(f"VLAN {vlan_id}: {vlan_name}")

    print("\nBuilding 2 VLANs:")
    for vlan_id, vlan_name in building2_vlans.items():
        print(f"VLAN {vlan_id}: {vlan_name}")


if __name__ == "__main__":
    display_vlans()
