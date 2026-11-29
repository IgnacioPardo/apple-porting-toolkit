---
source: [any]
target: [tvos]
tags: [validation, simulator, device, arm64, packaging, lifecycle]
evidence: observed
---
# Record Simulator and Apple TV acceptance separately

Use local smoke tests for behavior and reserve device claims for the same signed build running on the intended hardware.

## When it applies

A port builds for ARM64 on macOS or in Simulator and is being brought up on Apple TV.

## What to do

- Build against the intended SDK. Inspect the linked executable and embedded native dependencies with `xcrun vtool -show-build` for the Mach-O platform and `lipo -archs` for CPU slices. Record the SDK, deployment target, and exact artifact identity. Verify signing locally when applicable.
- Use the Mac and Simulator for controllable inputs, transitions, regression replays, and stress tests. Keep Simulator feature fallbacks scoped to that target.
- When hardware testing is in scope, log the exact installed artifact, hardware/OS, render profile, duration, and scene. Exercise physical controller input, focus and reconnect, audio, saving and relaunch, suspend/resume, and a sustained representative gameplay session as relevant.
- Record the highest completed milestone precisely. Linking, signature verification, launch, a visible menu, gameplay, and sustained target performance each require their own evidence.

## Evidence and limits

A Wii Simulator candidate reached controllable gameplay and recovered from injected presentation stalls. Its signed device build was verified locally, while its physical-device frame rate remained unmeasured. A GBA port reached a device rendering and audio smoke test, while subjective speaker, picture, and controller checks still needed human confirmation. [Apple's Metal Simulator guidance](https://developer.apple.com/documentation/metal/developing-metal-apps-that-run-in-simulator).
