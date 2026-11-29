---
source: [wii, xbox360]
target: [macos, tvos]
tags: [graphics, vulkan, moltenvk, metal, performance, benchmarking]
evidence: measured
---
# Benchmark the current renderer before replacing it

Time the guest, renderer, and presentation across a repeatable scene before committing to a new graphics backend.

## When it applies

A guest runs as ARM64, while frame pacing or image quality remains limited by the graphics compatibility path.

## What to do

- Pin the build, scene or input replay, warm-up, textures, internal resolution, and output resolution. Record baseline, candidate, then baseline again to expose run-to-run drift. Capture median and tail frame times, along with dropped or repeated presentations where available.
- Split CPU guest work, queue-lock wait, API submission, actual GPU time, and presentation. Count render-pass breaks, attachment stores/loads, upload traffic, and synchronous readbacks before attributing the cost to any one layer.
- Compare matched output if changing render passes, resolves, shader conversion, or readback. Apply one optimization at a time when possible and keep device-loss or corrupt-output runs in the evidence.
- Use an identical-output Metal prototype to test a bounded proposition. Re-measure whole-frame improvement on hardware before counting time moved to another stage as a win.

## Evidence and limits

In a Wii study, a Mac offscreen replay showed lower graphics wall times at reduced internal resolution, with some control drift. The runtime excluded live guest CPU, audio, input, and presentation. A narrow Metal submission prototype saved CPU time without a measured GPU-time gain. In an Xbox 360 study, changing invalidation and prefetch looked faster in selected runs but a subsequent launch lost the GPU device. Neither result established a whole-game speedup. [Apple's tile-based GPU session](https://developer.apple.com/videos/play/wwdc2020/10602/), [MoltenVK configuration](https://github.com/KhronosGroup/MoltenVK/blob/v1.4.2/Docs/MoltenVK_Configuration_Parameters.md#mvk_config_prefill_metal_command_buffers).
