# Open Questions

This page tracks the main unresolved technical questions.

## ASIC and mining-side hardware

- How does the photographed `G22` package marking map to Nano Labs' Cuckoo 1.0 silicon and any internal die revision?
- How many physical compute engines, memory dies and memory channels are present, and what is the graph-memory capacity?
- Do the 16 paired A/B register positions map to physical links, logical partitions, repeated controller views, or another structure?
- Which original per-position diagnostic or register specification can identify the A/B fields and control transitions?
- Which clock domains does the 27 MHz-marked board component feed?
- Are all exposed connector/header positions used in other product variants?

## UART protocol

- What is the exact meaning of every `cmd04` field?
- What does the per-result numeric field near the end of long result frames represent?
- Are there additional frame values or algorithm codes not yet observed?

## MCU firmware and power

- What is the exact MCU model?
- What is the complete mapping for all PMBus-like device addresses and rails?
- How much of the mining-side adaptive behavior depends on ACK/NACK versus watchdog progress counters?
- Which operation in the stock timer-3 service sequence maintains custom application execution, and what is the physical role of bit 11 at `0x4f000004`? The A4-only service candidate remained active through +24 seconds; the no-service control lost its custom marker by +12 seconds. The sequence includes pending/ACK handling, timer-control writes and a bit-11 toggle, so this comparison does not isolate any one operation or prove a reset mechanism.

## Board variants

- Which observed hardware differences are true G1 Mini variants versus shared firmware support for related boards?

## Global ASIC execution

- What exactly does the progress word `0x41000030` count or report, and can its changes be tied to one hardware phase?
- Does READY bit 0 latch a stable 44-word result snapshot until the firmware clears it?
- Which ASIC-internal operations turn the staged Grin work into a nonce and 42-edge cycle? The verified proof establishes the external behavior, not the internal graph pipeline.
- Can a second **distinct** work vector reproduce independently attributed work-to-proof behavior under the qualified A4 path? Two distinct live pool frames have reached the experimental custom path without a proof; the second returned from RUN and then reported a generic software run failure. The exact post-RUN cause remains unresolved.
- After timer service retained custom control, two distinct live pool challenges were staged and accepted with positive CMD01 responses, but no CMD04 appeared before the image's 64-event timer cap. Does progress `0x41000030` advance while READY remains low, and does a longer bounded run produce a work-bound proof? The short capped window alone cannot answer either question.
- A 180-second asynchronous run accepted eight distinct live pool work frames; the progress word changed on some, yet no CMD04 was captured. The unchanged image subsequently returned a mathematically valid proof for the earlier Stage E known-positive frame. Which difference in live work, lane/seed, READY cadence, stock progress recovery, or runtime state explains the new-challenge yield gap? The known-vector result does not isolate that cause.


## Distinguishing physical topology

- Is any original G22 A/B status or error field readable per index? A documented field is needed before using a readback to label a physical resource.
- Would non-destructive imaging of a matching spare package resolve logic and memory die boundaries? Even a clear image would not assign an A/B index to a die or channel.
- Does a different-pre-pow work frame produce a new attributed G22 proof? A saved offline vector rejects the prior Stage E proof. Two distinct live pool CMD00 frames produced no second proof; only the later diagnostic independently confirmed that the ASIC RUN store returned.
