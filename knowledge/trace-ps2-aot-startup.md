---
source: [ps2]
target: [macos, tvos]
tags: [aot, bring-up, indirect-dispatch, overlays]
evidence: observed
---
# Trace PS2 AOT startup through the first real missing dispatch

Use bounded execution and guest state to establish whether startup is blocked on translation, services, or incorrect runtime state.

## When it applies

The recompiled executable links, then stops or displays a black screen before reaching a menu. Early logs may also show sparse code, many control-flow warnings, or an apparent bad return.

## What to do

- Export actual code ranges, including disjoint function bodies, and keep data sections and callback tables explicit. Audit indirect callbacks, tail-jump wrappers, and overlays whose load addresses can overlap.
- Log the first unsupported dispatch and the last service progress. Use watchpoints to trace writes to corrupted guest state, especially saved return addresses and interrupt callback stacks.
- Drive guest I/O completion with a cadence appropriate to the hardware. Correlate disc lookup, IOP/RPC progress, DMA events, and actual rendered or audible milestones.
- Re-run the prior failure after each narrow change, then record the next blocking guest event.

## Evidence and limits

In one Mac experiment, splitting disjoint code ranges cleared a host stack overflow. Separately, a guest watchpoint located an interrupt callback overwrite of a saved return address. Disc lookup and paced audio DMA cleared earlier stalls. The resulting run stopped at another missing callback with a black screen, despite producing an ARM64 binary and exiting cleanly. Overlays, gameplay, and tvOS execution were still open.
