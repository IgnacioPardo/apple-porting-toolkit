# Apple Porting Toolkit

A shared library of techniques from bringing PSP, PS2, Wii, Xbox 360, GBA, and Unity projects to Apple Silicon. Use it when scoping a new port, diagnosing a regression, or handing off an iteration.

The starter library covers input identity, AOT bring-up, graphics profiling, audio timing, tvOS packaging, and save recovery. Each lesson pairs an action with the evidence behind it and the limits of that evidence. The per-project workflow is inspired by the [Apple Silicon Port Factory](https://github.com/mweinbach/apple-silicon-port-factory).

## Start a port or diagnose a blocker

Clone the toolkit and use Python 3.9 or later. The CLI uses the standard library.

```sh
git clone https://github.com/IgnacioPardo/apple-porting-toolkit.git
cd apple-porting-toolkit
python3 portkit.py start --source wii --target tvos --tag graphics
python3 portkit.py find "guest speed" --source ps2 --evidence measured
python3 portkit.py find --source psp --tag networking
```

`start` ranks applicable lessons by the requested topics and platforms. `find` searches the text and metadata. Add `--record my-port-tvos` to `start` for a local handoff that includes the selected lesson IDs. Reusing the ID returns the existing record path.

Port records default to `~/.local/share/apple-porting-toolkit/ports/`. Set `PORTKIT_RECORDS_DIR` to choose another location outside this checkout. Existing project handoffs work too. Keep exact game input identities, raw evidence, and package or signing information in the port workspace or local record as appropriate.

## Carry a lesson into the next port

At a meaningful milestone, record what ran, the build and environment, the exact scene or test, and the next blocker. Update an existing lesson when the new result changes what someone should do. Add one when the method or failure mode applies to future work.

```sh
python3 portkit.py new input-during-presentation-stall \
  --source wii --target tvos --tag input --tag diagnostics --evidence observed
# Fill the draft in knowledge/input-during-presentation-stall.md.
python3 portkit.py check
```

Use one or more platform labels in each lesson. The starter source labels are `psp`, `ps2`, `wii`, `xbox360`, `gba`, and `unity`. Use `any` for general lessons and target labels such as `macos` or `tvos` to scope platform guidance. Each evidence label describes the support for the lesson itself.

| Evidence | Meaning |
| --- | --- |
| `measured` | A comparison or diagnostic with recorded conditions and a quantitative result |
| `observed` | A bounded run, reproduction, build, or source inspection with a concrete finding |
| `proposed` | A hypothesis or procedure awaiting a confirming run |

Review the diff before publishing. Keep the public library focused on original code, reusable procedures, and sanitized findings. Game files, generated game code, captures, private links, and device or signing identifiers belong with the originating project.

## Use from Codex

Install the bundled skill once so it can find this checkout from other projects. Run these commands from the toolkit checkout.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/apple-porting" "$HOME/.agents/skills/apple-porting"
```

In a new porting session, Codex can discover [Apple Porting](skills/apple-porting/SKILL.md) by topic. Invoke it explicitly with `$apple-porting` if needed. It uses this checkout to retrieve guidance and capture lessons. Keep the checkout at the linked location, and review and commit toolkit changes alongside the port milestone when ready.

## Development

```sh
python3 portkit.py check
python3 -m unittest discover -s tests
```

[MIT license](LICENSE).
