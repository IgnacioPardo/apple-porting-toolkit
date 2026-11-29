---
source: [any]
target: [any]
tags: [intake, provenance, aot, packaging]
evidence: observed
---
# Identify the exact game revision before choosing a port route

Inspect a game image's contents and identity before spending time on translation, core selection, or debugging.

## When it applies

The same title ships on multiple consoles, or an AOT runtime expects a specific region, executable, or mod overlay.

## What to do

1. Inspect the image and filesystem read-only. Look for console-specific metadata such as PSP's `PSP_GAME/PARAM.SFO` and PS2's `SYSTEM.CNF` boot entry. Check the executable format and architecture as independent signals.
2. Record the edition, region, revision, executable hash, required firmware or BIOS, and mod/content versions in the port's local manifest. Model the base image and overlay as distinct inputs. Verify them before extracting or translating.
3. Stage outputs in a separate directory. Test a mismatched image and a missing input, and confirm each fails early with an actionable error.

## Evidence and limits

A sports title's compressed image turned out to contain the PSP edition when the planned core required PS2. A separate Xbox 360 recompilation also required the executable matching the full game and its overlay. These observations establish the need for identity checks. The accepted revision and packaging rules belong to each port.
