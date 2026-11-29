---
source: [wii, xbox360]
target: [macos, tvos]
tags: [audio, timing, graphics, lifecycle, diagnostics]
evidence: measured
---
# Trace audio content through the guest, queue, and host output

Align short captures and timestamps at each boundary to determine where music first goes silent, resets, or falls behind.

## When it applies

Playback has gaps, repeats, or latency. Buffer counters alone provide ambiguous evidence, especially under graphics load.

## What to do

1. Record synchronized source or decoder, guest mixer/DMA submission, and host output samples. Track content progression, sample cadence, queue depth, underruns, and dropped capture frames. Send captures to a bounded buffer and write them from outside the realtime callback.
2. Compare against known content and explain the capture boundary. Check whether silence or repeated content is already present in the submitted stream. Keep speaker-chain tests distinct from software PCM checks.
3. Correlate the first bad guest event with graphics waits, guest interrupt timing, and lifecycle events. Use a short, bounded local stall to see whether the failure reproduces and recovers.
4. Recheck release or acknowledge timing rather than compensating with a deeper queue alone. Report the scene, duration, and lifecycle transitions actually exercised.

## Evidence and limits

In a Wii port, a healthy host queue coexisted with intentional guest voice resets after delayed graphics work. A forced local graphics stall reproduced the symptom. A later device capture verified normal loops for a named menu scenario after adjusting completion ordering. A separate lifecycle run still observed an intermittent restart. An Xbox 360 study also observed healthy audio submission with unresolved audible quality, motivating checks at multiple audio boundaries.
