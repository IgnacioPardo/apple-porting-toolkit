---
source: [psp]
target: [macos, tvos]
tags: [networking, ppsspp, adhoc, compatibility]
evidence: observed
---
# Validate PSP ad hoc after the lobby transition

For a PSP relay or interoperability port, verify the session through discovery, match setup, and actual gameplay.

## When it applies

PPSSPP players can see each other, but challenges fail or peers disappear when the guest moves from a lobby to the game room.

## What to do

1. Establish a reference with two clients of the same game revision. Observe discovery, matching events, peer addressing, and game packets separately.
2. Measure real datagram sizes and check the host socket behavior. Preserve peer identity and transport state across the room transition, and compare teardown ordering with the reference client.
3. Verify kickoff and sustained gameplay. Record how long it ran, whether the peers used the same host or network, and whether a full match completed.
4. Treat a different platform edition as a separate compatibility question. Check game payload and simulation semantics before assuming a transport change can bridge it.

## Evidence and limits

A native ARM64 PPSSPP client and a browser build of the same PSP game reached gameplay after fixing a large handshake datagram and retaining peer state through the room change. Separate testing reached gameplay with a remote peer. The captured tests did not establish a complete match. Another PSP-to-PC edition investigation confirmed ad hoc discovery on PSP and found no verified match path between editions.
