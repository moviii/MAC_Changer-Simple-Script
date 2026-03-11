#!/usr/bin/env python3

import subprocess
import re

def get_current_mac(interface):
    result = subprocess.check_output(["ifconfig", interface]).decode()
    mac = re.search(r"([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}", result)
    if mac:
        return mac.group(0)
    return None


def change_mac(interface, new_mac):
    print("\n[+] Changing MAC address...\n")

    subprocess.run(["ifconfig", interface, "down"])
    subprocess.run(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.run(["ifconfig", interface, "up"])


def is_valid_mac(mac):
    pattern = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"
    return re.match(pattern, mac)


print("========================================")
print("      MAC Address Changer Tool")
print("========================================")

interface = input("Enter network interface (example: eth0, wlan0): ")
current_mac = get_current_mac(interface)

if current_mac:
    print(f"[+] Current MAC Address: {current_mac}")
else:
    print("[-] Could not read MAC address.")

new_mac = input("Enter new MAC address: ")

if not is_valid_mac(new_mac):
    print("[-] Invalid MAC address format.")
    exit()

change_mac(interface, new_mac)

updated_mac = get_current_mac(interface)

if updated_mac == new_mac:
    print(f"[+] MAC successfully changed to {updated_mac}")
else:
    print("[-] MAC address change failed.")