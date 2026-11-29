---
name: apple-porting
description: Reuse and record verified lessons when scoping, building, debugging, or handing off game ports and console runtimes for Apple Silicon, including native ARM64, macOS, tvOS, and Apple TV work.
---

# Apple Porting

Resolve this skill file to its real path if it is installed as a symlink. The toolkit root is two directories above the skill directory and contains `portkit.py` and `knowledge/`.

## Starting an iteration

- Identify the guest platform, Apple target, and current blocker. Run `python3 <toolkit>/portkit.py start --source <guest> --target <target>` with relevant `--tag` values. Use `find` for narrower queries during debugging and open the matching Markdown files for the procedures and evidence limits.
- For a multi-session port, use its existing handoff or add `--record <stable-port-id>` to `start` to keep a local record. Resume with the same ID. The command prints the record's path.
- Match lessons to the actual execution route and product. Make claims at the level of the evidence, including which executable, scene, and environment were tested.

## Closing an iteration

- Update the port handoff with the verified outcome, reproduction details, and remaining blocker. Keep raw logs, captures, game files, generated code, and signing or device information in their local workspace.
- Search the toolkit for the finding. Update the existing lesson when this result changes its procedure or evidence limits. Use `portkit.py new` for a new transferable lesson. Include what someone can reproduce, observed failures or results, and which conclusions still need verification.
- Run `python3 <toolkit>/portkit.py check` after editing the library and identify the changed notes in the handoff. Keep the local edits available to future sessions. Publish changes when the user authorizes publication.
