# 🔀 MAC Address Changer

A simple yet powerful command-line tool written in Python to **view and change the MAC address** of a network interface on Linux systems.

---

## 📋 Features

- Displays the **current MAC address** of any network interface
- Validates MAC address format before applying changes
- Changes the MAC address using `ifconfig`
- Confirms whether the change was **successfully applied**

---

## 🛠️ Requirements

- **OS**: Linux (uses `ifconfig`)
- **Python**: 3.x
- **Privileges**: Must be run as `root` or with `sudo`
- **Dependency**: `net-tools` package (provides `ifconfig`)

Install `net-tools` if not already installed:

```bash
sudo apt install net-tools
```

---

## 🚀 Usage

```bash
sudo python3 mac_changer.py
```

You will be prompted to enter:
1. The **network interface** (e.g., `eth0`, `wlan0`)
2. The **new MAC address** in the format `XX:XX:XX:XX:XX:XX`

### Example

```
========================================
      MAC Address Changer Tool
========================================
Enter network interface (example: eth0, wlan0): eth0
[+] Current MAC Address: aa:bb:cc:dd:ee:ff
Enter new MAC address: 00:11:22:33:44:55
[+] Changing MAC address...
[+] MAC successfully changed to 00:11:22:33:44:55
```

---

## ⚠️ Disclaimer

This tool is intended for **educational and ethical use only**. Changing your MAC address may violate the terms of service of some networks. Always ensure you have proper authorization before using this tool.

---

## 📁 Project Structure

```
Linnux/
├── mac_changer.py   # Main script
└── README.md        # Project documentation
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
