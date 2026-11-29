---
source: [any]
target: [any]
tags: [provenance, packaging, aot, toolchain, validation]
evidence: observed
---
# Record enough to rebuild the tested artifact

Tie each acceptance result to the actual executable and the inputs used to produce it.

## When it applies

Generated code, patched runtimes, vendor builds, and signing are staged by different commands, or an experiment ships a candidate from a mutable workspace.

## What to do

- Record source and dependency pins, patch order, identity of the local input revisions, compiler/SDK and flags, generated-input settings, packaging switches, and executable hash. Put commands and the artifact's local location in the port's handoff.
- Keep a rebuild path that applies the pinned patch series from a clean tree. Verify patch application and compare the unsigned executable or other stable build outputs. Record signing and installation as later steps, since signing can change packaged bytes.
- Attach run evidence to the exact artifact and configuration. Retain unsuccessful experiments as scoped reports, and move a workaround into the normal build only with the necessary correctness checks.

## Evidence and limits

A signed Wii candidate existed whose exact assembly the normal mutable build tree could not yet reproduce. Recording the candidate manifest and accepted settings preserved the handoff. Later patch verification confirmed the maintained runtime could be rebuilt from a pinned upstream checkout and its cumulative patch. This was evidence for runtime source reproduction, with exact packaged artifact reproduction still a separate check.
