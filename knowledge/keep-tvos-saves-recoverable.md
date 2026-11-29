---
source: [any]
target: [tvos]
tags: [saves, storage, lifecycle, packaging]
evidence: observed
---
# Prove tvOS save recovery across relaunch and data loss

Separate reconstructable files from player progress and exercise backup or recovery with a disposable save before claiming persistence.

## When it applies

A tvOS port stores extracted game data, runtime caches, save files, settings, or local snapshots on the same device.

## What to do

- Classify extracted content and generated caches as reconstructable. Specify what writes player state and what can recover it. Plan bounded preferences for small state or a tested backup or sync path for larger saves.
- Keep the app identity stable across updates when testing save continuity. Prove the state through normal relaunch, upgrade, backgrounding, and data-loss recovery as applicable.
- Test interrupted writes, a bad current snapshot, and recovery of a previous valid copy. If the design relies on manual backup, test both export and restore and record the commands in the port's handoff.

## Evidence and limits

A Wii-derived Apple TV build verified normal relaunch persistence and a Mac-side backup on physical hardware. Purge recovery was still open. A Unity helper validated bounded current and previous snapshots in the Editor, while device durability needed separate checks. [Apple's tvOS storage guidance](https://developer.apple.com/library/archive/documentation/General/Conceptual/AppleTV_PG/), [Unity helper validation](https://github.com/IgnacioPardo/cuphead-apple-port-tools/blob/main/docs/validation.md).
