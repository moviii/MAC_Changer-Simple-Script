## Change and motivation

<!-- Describe the user problem, the change and the linked issue. -->

## Verification

Run `python3 -m py_compile mac_changer.py`. For behavior changes include a mock-based test for the happy path and a failure path, with no elevated permissions or changes to host networking.

<!-- List what you ran, what passed and what remains untested. -->

## Review checklist

- [ ] I checked the issue's acceptance criteria and described any remaining gaps.
- [ ] I updated the relevant documentation or explained why no update was needed.
- [ ] I checked the diff for sensitive or unrelated files.

Use fixtures and mocks only. Do not run the interactive script against a real adapter during review. Keep personal addresses and machine-specific output out of issues and PRs.
