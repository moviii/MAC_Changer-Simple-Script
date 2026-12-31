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

### A valid format is not a confirmed change

The program goes through three stages. Each one answers a different question.

| Stage | Function | What it tells you | What it does not tell you |
| --- | --- | --- | --- |
| 1. Format check | `is_valid_mac` | The text has six pairs of hexadecimal digits separated by colons | Whether the address suits your network or the system will accept it |
| 2. System request | `change_mac` | The commands were started | Whether they worked. Their exit codes are not checked |
| 3. Readback | `get_current_mac`, then a comparison | The address the system reports now is the same text that was typed | Whether the network connection works |

Only the third stage supports the message `MAC successfully changed`. The program exits with 0 in that case, 1 when the readback differs and 2 when the format is wrong.

**An invented example.** Someone types a well-formed address, so stage 1 passes. The system refuses the request in stage 2, and the program does not notice. In stage 3 the interface still reports the old address, and the program prints `MAC address change failed.` The format was valid the whole time.

That message does not mean that nothing happened. The interface was asked to go down before the change and up after it, and either step can fail on its own. The comparison also treats `AA` and `aa` as different, so a change can be reported as failed when only the letter case differs. Look at the interface state with your normal local tools before you continue.

## Troubleshooting

If `command -v ifconfig` prints nothing, check the package installation and whether your shell includes the system administration directory in its path. When reporting a parsing problem, use fabricated command output and omit actual device identifiers.

## Contributing

Browse [starter issues](https://github.com/moviii/MAC_Changer-Simple-Script/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) and read the [contribution guide](CONTRIBUTING.md). Please include a small, reproducible example and your verification results.

## License

Original project code and documentation are available under the [MIT license](LICENSE). Python and system utilities retain their own licenses.

## Troubleshooting startup errors

These checks only read system state; they do not change any interface.

| Symptom | Likely cause | Read-only check | What to do |
| --- | --- | --- | --- |
| `FileNotFoundError` or "command not found" mentioning `ifconfig` | The `net-tools` package is not installed, so the script cannot read the interface | `command -v ifconfig` prints nothing | Install `net-tools` using your distribution's package manager, then try again |
| "Could not read MAC address" right after entering the interface name | The interface name does not exist on this machine (typo, or a different name such as `enp0s3` instead of `eth0`) | `ip link show` lists the real interface names | Re-run and enter a name from that list exactly as shown |
| "Operation not permitted" or a permission error when the change is requested | The account is not allowed to administer network interfaces on this machine | `id` shows your user and groups | Stop and ask the system administrator for help. Do not retry with broader privileges or on a machine you do not administer |
