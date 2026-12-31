# Development environment checklist

These checks are read-only: none of them changes a network interface, and none needs elevated privileges. Run them from the repository root before opening a pull request.

## Contributor checks (no interface changes)

- [ ] Python 3 is available: `python3 --version`
- [ ] The script parses without syntax errors: `python3 -m py_compile mac_changer.py`
- [ ] The test suite passes: `python3 -m pytest`

## Runtime dependency (only needed to actually run the tool)

The script shells out to `ifconfig` (from the `net-tools` package) when it runs. You do not need it installed to work on documentation or tests. To check whether it is present:

```sh
command -v ifconfig
```

If that prints nothing, `ifconfig` is not installed; see the troubleshooting section in the README.

## What these checks cannot verify

Passing the checks above does not prove the tool works on real hardware. They cannot verify that an interface accepts a new address, that the driver reports the change back, or that you have permission to administer the interface. Those can only be confirmed by running the tool on a machine and interface you administer.
