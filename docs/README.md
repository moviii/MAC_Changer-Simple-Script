# Documentation

Find what you need by what you want to do.

## Use the script

- [Setup](../README.md#setup): requirements, download and a syntax check that does not run the program.
- [Before using the script](../README.md#before-using-the-script): what to record first, and what the script does not check or undo. Read this before any change.
- [Troubleshooting](../README.md#troubleshooting): what to do when `ifconfig` is not found.

A change disconnects the interface for a moment. Use only a device you own or administer, as the [notice at the top of the README](../README.md#mac-address-changer) explains.

## Understand the code

- [Code guide](../README.md#code-guide): what each function does.
- [mac_changer.py](../mac_changer.py): the whole program. It asks for input as soon as it is run or imported.
- [tests](../tests): offline tests. They replace every system call with a mock.

## Get help or contribute

| You want to | Do this |
| --- | --- |
| Ask for help, or report that something is wrong | Use the [bug report form](https://github.com/moviii/MAC_Changer-Simple-Script/issues/new?template=bug_report.md). Describe what you expected and what happened. You do not need to know the cause or write code |
| Suggest an improvement | Use the [improvement form](https://github.com/moviii/MAC_Changer-Simple-Script/issues/new?template=feature_request.md) |
| Submit a fix or a documentation change | Follow [Submit a change](../CONTRIBUTING.md#submit-a-change). A pull request includes the change and the results of the [checks](../CONTRIBUTING.md#check-your-work) you ran |
| Report a security problem | Tell the maintainer privately, as described in [Privacy and collaboration](../CONTRIBUTING.md#privacy-and-collaboration) |

Use made-up interface names and addresses in issues and pull requests.

## License

The project's own code and documentation use the [MIT license](../LICENSE).

[Back to the main README](../README.md)
