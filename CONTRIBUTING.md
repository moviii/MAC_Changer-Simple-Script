# Contributing to MAC Address Changer

## Find your first task

Browse [good first issues](https://github.com/moviii/MAC_Changer-Simple-Script/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) or [help wanted](https://github.com/moviii/MAC_Changer-Simple-Script/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22). Check existing comments and linked pull requests before starting. If a task is free, describe your approach in a comment so others can coordinate.

### Linux and Python

Read `mac_changer.py` as text. It prompts at module scope, so importing it can trigger actions. Keep input validation and error reporting independent from subprocess calls. Use an isolated test double for every external call.

## Submit a change

1. Fork the project and create a short branch from the current `main`. A small documentation change can be made in the GitHub web editor.
2. Follow the [setup guide](README.md#setup). Keep one user problem per pull request. Avoid unrelated formatting or regenerated files.
3. Check your work using the guidance below. Include the environment and results in your pull request, along with any skipped checks.
4. Open the pull request against `moviii/MAC_Changer-Simple-Script:main`. Use `Closes #123` only if the change resolves the entire issue. Revise on the same branch when reviewers leave feedback.

## Check your work

Run `python3 -m py_compile mac_changer.py`. Run `python3 -m unittest discover -s tests` for the offline checks. For behavior changes include a mock-based test for the happy path and a failure path, with no elevated permissions or changes to host networking.

For a documentation change, preview the rendered Markdown, follow relative links and check the instructions from a clean checkout. For a bug fix, describe what failed before the change and how to reproduce the corrected result.

## Privacy and collaboration

Use fixtures and mocks only. Do not run the interactive script against a real adapter during review. Keep personal addresses and machine-specific output out of issues and PRs.

Tell the maintainer privately about sensitive defects. Avoid public reproduction details for security problems. Keep feedback specific and respectful, give credit for others' work and submit only material you can share under the [MIT license](LICENSE).
