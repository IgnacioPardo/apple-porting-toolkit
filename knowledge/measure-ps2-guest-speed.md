---
source: [ps2]
target: [macos, tvos]
tags: [no-jit, interpreter, timing, performance, aot]
evidence: measured
---
# Measure PS2 game speed from the guest clock

Verify the active CPU backend and count guest vertical syncs over monotonic wall time when evaluating a no-JIT route.

## When it applies

You are choosing between interpreter, JIT, and AOT for a PS2 title, or the frontend reports smooth presentation while gameplay runs slowly.

## What to do

1. Record EE, IOP, and VU backend selection and whether executable code memory was allocated. Confirm the intended mode after launch and after loading a checkpoint.
2. Use matched settings and the same executable and restorable gameplay checkpoint when comparing modes. Measure guest vertical syncs per second, relative emulation speed, and rendered frames as distinct metrics.
3. Check interpreter save and restore. Save-state helpers must account for dynarec workers that the interpreter never starts.
4. Carry a host baseline forward and measure the actual TV target separately when there is an eligible device build.

## Evidence and limits

In a roughly 60-second match sample on an ARM64 M4 Mac, the same core produced about 59.8 guest vertical syncs per second with JIT and 16.4 with the interpreter. The frontend overlay showed about 120 FPS. A save-state stall came from waiting on a worker that was absent in interpreter mode. The matched wall-time samples restored the same checkpoint but played different durations of guest time. Apple TV speed remains a separate measurement.
