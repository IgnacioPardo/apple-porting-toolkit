---
source: [wii]
target: [macos, tvos]
tags: [aot, arm64, abi, mach-o, memory, floating-point]
evidence: observed
---
# Port the Darwin ARM64 runtime at its platform boundaries

Move compatible instruction helpers, guest memory, cooperative context switches, and object emission together so the translated guest keeps the same semantics.

## When it applies

A PowerPC recompiler emits code for a Windows/Linux x86-64 runtime and you want an Apple ARM64 target, or you are reusing host work from a related recompiler.

## What to do

- Audit the translator, runtime, and vendored dependencies at their pinned revisions. Inventory x86 SIMD and floating-point state, fixed guest memory addresses and aliases, fiber switches, assembler directives, and linker flags.
- Port paired/quantized and fused floating-point helpers with their rounding and exception semantics. Verify representative cases against the reference path.
- Check host page size at runtime. Keep guest address translation and aliasing consistent with generated loads and stores. Test memory mapping and guard pages independently of game startup.
- Verify a context-switch probe against the Darwin ABI. Emit data for the target object format and check Mach-O sections and symbol spelling, particularly when the translator host and output target can differ.
- Keep game-specific module layout, scheduling, and graphics behavior intact when integrating shared host code. Cross-compile the probes and build both the device and Simulator products as relevant.

## Evidence and limits

A Wii runtime reuse assessment found required changes split between the Apple host, runtime, and translator. Mach-O data emission and the Darwin context-switch code cross-compiled for tvOS. The reuse assessment established integration seams and compile feasibility. The receiver game's end-to-end behavior still required runtime tests.
