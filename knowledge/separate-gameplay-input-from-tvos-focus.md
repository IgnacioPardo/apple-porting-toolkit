---
source: [gba]
target: [tvos]
tags: [input, gamecontroller, focus, lifecycle, validation]
evidence: observed
---
# Separate tvOS gameplay input from menu focus

Define who receives controller events in gameplay and settings, and test the transition between the two.

## When it applies

A controller works in native menus but duplicates presses, loses held inputs, or triggers pause unexpectedly during gameplay.

## What to do

- Give gameplay an explicit owner, such as a `GCEventViewController` using the GameController profile directly. Restore focus navigation while native settings are active, and restore gameplay routing when settings close.
- Track held state separately for each input source and combine it at the guest input boundary. An idle remote polling snapshot should preserve a button held on an attached gamepad.
- Exercise single presses, chords, release, remote buttons, focus transitions, and reconnect. Verify the physical button mapping and controller-to-screen behavior on hardware.

## Evidence and limits

A native GBA port removed a duplicate route between tvOS play/pause and the guest Start button and restored focus handling while settings were open. Writable controller-profile tests exercised held buttons, chords, release, and merged inputs. Physical controller feel and end-to-end latency still needed measurement.
