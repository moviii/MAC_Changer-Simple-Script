# MAC Address Changer

A small interactive Python script for Linux network-interface administration. It reads an interface address with `ifconfig`, checks the typed address format and reads the interface again after a requested change.

> **Use an isolated lab device you own or administer.** A change temporarily brings the interface down and can disconnect a remote session. The script has no automatic rollback. Use a local console and keep a separate recovery path available.

[Documentation index](docs/README.md): find setup, safety notes, help and tests by task.

## Setup

Python 3, Git and the Linux `net-tools` package are required for the full program. There are no third-party Python packages. On Debian or Ubuntu, install missing tools with `sudo apt install git python3 net-tools`.

```bash
git clone https://github.com/moviii/MAC_Changer-Simple-Script.git
cd MAC_Changer-Simple-Script
python3 --version
command -v ifconfig
python3 -m py_compile mac_changer.py
```

The last command checks Python syntax without running the interactive program. Documentation and mock-based tests need no administrator privileges.

## Before using the script

The entry point is [mac_changer.py](mac_changer.py). It prompts immediately when run or imported. It asks for an interface name and a colon-separated address. A valid format alone cannot establish that an address is appropriate for a particular network.

- Record the original configuration using your normal administration tools before any approved change.
- The operating system controls whether a change is allowed. Stop on permission errors or an unknown interface.
- If an operation fails, check the interface state using your normal local recovery procedure. Some subprocess exit codes go unchecked, and the final string comparison is case-sensitive.

## Code guide

| Function | Responsibility |
| --- | --- |
| `get_current_mac` | Parse the first matching address from the command output |
| `is_valid_mac` | Check the six-pair text format |
| `change_mac` | Request the interface state changes |

## Troubleshooting

If `command -v ifconfig` prints nothing, check the package installation and whether your shell includes the system administration directory in its path. When reporting a parsing problem, use fabricated command output and omit actual device identifiers.

## Contributing

Browse [starter issues](https://github.com/moviii/MAC_Changer-Simple-Script/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) and read the [contribution guide](CONTRIBUTING.md). Please include a small, reproducible example and your verification results.

## License

Original project code and documentation are available under the [MIT license](LICENSE). Python and system utilities retain their own licenses.
