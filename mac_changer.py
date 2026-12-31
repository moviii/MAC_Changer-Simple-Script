#!/usr/bin/env python3
"""Interactive MAC address changer. Prompts and success output go to stdout; failure messages go to stderr.

Exit codes:
    0   Success (requested MAC address was verified).
    1   Failure (requested MAC address could not be verified).
    2   Validation failure (invalid MAC address format).
    130 Cancelled by user (KeyboardInterrupt or EOF).
"""

import subprocess
import re
import sys

EXIT_OK = 0
EXIT_FAILURE = 1
EXIT_INVALID_INPUT = 2
EXIT_CANCELLED = 130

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

try:
    interface = input("Enter network interface (example: eth0, wlan0): ")
    current_mac = get_current_mac(interface)

    if current_mac:
        print(f"[+] Current MAC Address: {current_mac}")
    else:
        print("[-] Could not read MAC address.", file=sys.stderr)

    new_mac = input("Enter new MAC address: ")
except (KeyboardInterrupt, EOFError):
    print("\n[-] Operation cancelled.", file=sys.stderr)
    sys.exit(EXIT_CANCELLED)

if not is_valid_mac(new_mac):
    print("[-] Invalid MAC address format.", file=sys.stderr)
    sys.exit(EXIT_INVALID_INPUT)

change_mac(interface, new_mac)

updated_mac = get_current_mac(interface)

if updated_mac == new_mac:
    print(f"[+] MAC successfully changed to {updated_mac}")
    sys.exit(EXIT_OK)
else:
    print("[-] MAC address change failed.", file=sys.stderr)
    sys.exit(EXIT_FAILURE)
