---
name: Linux compatibility report
about: Report whether the tool works on your Linux distribution
title: "[compatibility]: "
labels: compatibility
---

<!-- Please do not include real hardware (MAC) addresses, hostnames, IP addresses, or other private details. Use placeholders such as 00:11:22:33:44:55 if an example address is needed. -->

## Environment

- Distribution and release (for example, Debian 12, Fedora 41):
- Python version (`python3 --version`):
- Is `ifconfig` available? (`command -v ifconfig` prints a path, or nothing):
- Interface type (wired, Wi-Fi, virtual machine, container):

## What happened

Describe what you ran and what you saw. Paste only the relevant output, with real addresses and hostnames removed.

## Expected behavior

What did you expect to happen?

## Example (fictional)

- Distribution and release: Example Linux 1.0
- Python version: Python 3.12.0
- `command -v ifconfig`: /usr/sbin/ifconfig
- Interface type: virtual machine
- What happened: The current address was read correctly, but the change was not verified.
