# Open Questions

This page tracks the main unresolved technical questions.

## ASIC and mining-side hardware

- How does the photographed `G22` package marking map to Nano Labs' Cuckoo 1.0 silicon and any internal die revision?
- How many physical compute engines, memory dies and memory channels are present, and what is the graph-memory capacity?
- Do the 16 paired A/B register positions map to physical links, logical partitions, repeated controller views, or another structure?
- Which original per-position diagnostic or register specification can identify the A/B fields and control transitions?
- Which clock domains does the 27 MHz-marked board component feed?
- Which physical domains, if any, do the two `0x400001xx` control triplets govern? The [stock-order reassertion screen](clock-control-reassertion-screen.md) establishes that guarded writes preceded valid work, but it did not measure a clock or identify a divider, mux or downstream net.
- Are all exposed connector/header positions used in other product variants?

## UART protocol

- What is the exact meaning of every `cmd04` field?
- What does the per-result numeric field near the end of long result frames represent? *Answered:* bytes 183–184 are graphs completed in the last 120 seconds. See [performance controls](g22-performance-controls.md).
- Are there additional frame values or algorithm codes not yet observed?

## MCU firmware and power

- What is the exact MCU model?
- What is the complete mapping for all PMBus-like device addresses and rails?
- How much of the mining-side adaptive behavior depends on ACK/NACK versus watchdog progress counters?
- Which operation in the stock timer-3 service sequence maintains custom application execution, and what is the physical role of bit 11 at `0x4f000004`? The A4-only service candidate remained active through +24 seconds; the no-service control lost its custom marker by +12 seconds. The sequence includes pending/ACK handling, timer-control writes and a bit-11 toggle, so this comparison does not isolate any one operation or prove a reset mechanism.

## Board variants

- Which observed hardware differences are true G1 Mini variants versus shared firmware support for related boards?

## Global ASIC execution

- What exactly does the progress word `0x41000030` count or report, and can its changes be tied to one hardware phase? *Partly answered:* it is a step code within one graph, and hangs occur at step 13. See [performance controls](g22-performance-controls.md).
- Does READY bit 0 latch a stable 44-word result snapshot until the firmware clears it?
- Does the G22 miss the same proofs every time? Factory runs return about 86 % of the proofs their graph count predicts, and saved work contains valid proofs that were never returned. Replaying those graphs would tell a design limit from a timing or delivery loss. See [where the missing proofs go](graph-normalized-proof-yield.md).
- Which ASIC-internal operations turn the staged Grin work into a nonce and 42-edge cycle? The verified proof establishes the external behavior, not the internal graph pipeline.
- The first short distinct-work attempts did not return a new proof before their bounds, but later custom runs established 57 independently attributed exact-work proofs across 149 distinct work dispatches in one hour. Which ASIC work, READY, MCU result-send or host-parse phases explain the remaining low proof delivery relative to the historical stock-path count? The [phase ledger](custom-proof-delivery-ledger.md) cannot count those upstream phases.
- The 180-second asynchronous attempt saw changing progress values on some work but no captured CMD04, while a later longer hybrid hour produced many distinct-work proofs. Was the earlier difference caused by work exposure, lane/seed, READY cadence, rescue timing, transport, or another state? The saved records do not isolate a cause.


## Distinguishing physical topology

- Is any original G22 A/B status or error field readable per index? A documented field is needed before using a readback to label a physical resource.
- Would non-destructive imaging of a matching spare package resolve logic and memory die boundaries? Even a clear image would not assign an A/B index to a die or channel.
