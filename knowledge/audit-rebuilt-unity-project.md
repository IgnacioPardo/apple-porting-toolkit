---
source: [unity]
target: [macos, tvos]
tags: [unity, il2cpp, metal, assets, validation, provenance]
evidence: observed
---
# Audit rebuilt Unity references and shaders before exporting

Use a separate consumer project and verify scene and shader assumptions before building the native Apple player.

## When it applies

An existing Unity project is being migrated across editor versions or assembled locally from supplied source and assets.

## What to do

- Pin the Editor version and keep local source, dependencies, assets, and generated projects in a separate workspace from portable tooling.
- Audit missing script references in scenes and prefabs. Rebind deliberately, preserving serialized behavior. Check material shader variants with the graphics device and keyword sets actually used, then inspect representative scenes.
- Build with the intended target and scripting backend. For native Apple output, inspect the architecture and selected rendering API. Validate startup, game content, audio, persistence, and lifecycle in the resulting app.

## Evidence and limits

A published helper set compiled in a fresh Unity project and its save checks passed against Editor preferences. A shader compile report measures compiler acceptance for the exercised variants. Visual parity, activated integration hooks, and a complete game's physical-device behavior need dedicated runtime evidence. [Apple helper integration](https://github.com/IgnacioPardo/cuphead-apple-port-tools/blob/main/docs/apple-integration.md), [tooling validation](https://github.com/IgnacioPardo/cuphead-apple-port-tools/blob/main/docs/validation.md).
