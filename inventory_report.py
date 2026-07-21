#!/usr/bin/env python3
"""Starter file for Lab 2. Complete each TODO in Lab2.md."""

course_name = "Cisco DevNet Associate"
site_name = "training-campus"
site_coordinates = (21.0285, 105.8542)
maintenance_mode = False

devices = [
    {
        "name": "edge-r1",
        "role": "router",
        "management_ip": "192.0.2.10",
        "enabled": True,
        "latency_ms": 18.4,
        "tags": ["wan", "critical"],
    },
    {
        "name": "access-sw1",
        "role": "switch",
        "management_ip": "192.0.2.21",
        "enabled": True,
        "latency_ms": 4.8,
        "tags": ["campus", "access"],
    },
    {
        "name": "lab-fw1",
        "role": "firewall",
        "management_ip": "192.0.2.30",
        "enabled": False,
        "latency_ms": None,
        "tags": ["security", "maintenance"],
    },
]

while True:
    raw_threshold = input("Latency warning threshold in ms [20]: ").strip()
    if raw_threshold == "":
        warning_threshold = 20.0
        break
    try:
        warning_threshold = float(raw_threshold)
    except ValueError:
        print("Enter a number, such as 20 or 12.5.")
        continue
    if warning_threshold <= 0:
        print("Threshold must be greater than zero.")
        continue
    break
print(f"\n{course_name} inventory")
print(f"Site: {site_name} at {site_coordinates}")
print("-" * 68)

enabled_count = 0
latencies = []
roles = set()

for device in devices:
    roles.add(device["role"])
    if not device["enabled"]:
        state = "DISABLED"
        latency_text = "not measured"
    else:
        state = "ENABLED"
        enabled_count += 1
        latency = device["latency_ms"]
        if latency is None:
            latency_text = "unknown"
        else:
            latencies.append(latency)
            latency_text = f"{latency:.1f} ms"
            if latency > warning_threshold:
                latency_text += " WARNING"

    print(
        f"{device['name']:<14} {device['role']:<10} "
        f"{device['management_ip']:<15} {state:<8} {latency_text}"
    )

print("-" * 68)
print(f"Devices: {len(devices)}")
print(f"Enabled: {enabled_count}")
print(f"Roles: {', '.join(sorted(roles))}")
if latencies:
    print(f"Average measured latency: {sum(latencies) / len(latencies):.1f} ms")

print("\nConnection-attempt simulation")
for attempt in range(1, 4):
    if maintenance_mode:
        print("Maintenance mode; attempts skipped.")
        break
    print(f"Attempt {attempt} of 3")
    if attempt < 3:
        print("  Simulated timeout; retrying.")
        continue
    print("  Simulated connection succeeded.")

