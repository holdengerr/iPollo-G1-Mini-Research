# MCU Firmware

This page covers the stock mining-side MCU firmware family, including `Mini-G22` images and loader variants.

## Current state

- **Custom firmware runs on it.** The controller is a 32-bit RISC-V processor. Project-written code has mined for an hour on it, after the factory startup. [Hybrid hour](../reverse-engineering/one-hour-asic-work-result.md). MEASURED
- **A start without any factory code** has been built and tested offline only. [Source](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/tree/main/experimental/custom-g22-r41)
- **Linux can stop computing** by holding the clock gates and clearing two restart timers. [Method](../hardware/physical-standby.md). MEASURED
- **The watchdog** resets a hung engine about 1.5 times a minute at the installed setting. The one in the December 4 custom build reacted much later, which cost working time. A corrected version waits for a hardware test. [Performance controls](../reverse-engineering/g22-performance-controls.md)

A controlled [loader-tail comparison](loader-tail-comparator.md) independently read the patched tail's marker after retaining the original loader setup and checksum publications. A compact source-owned entry's marker was not observed in a different transfer envelope. The result qualifies visible post-stock loader-context publication, while the exact necessary setup and cold-boot independence remain unresolved.

## Confirmed

- The mining side uses a separate MCU firmware path from the Linux host userspace.
- Firmware performs regulator configuration and readback through PMBus-like register access.
- Firmware contains autonomous frequency/DDR adjustment logic based on runtime stability signals.

## Timing sources

The [G22 clock survey](../reverse-engineering/g22-clock-evidence.md) checks standard counter instructions in mapped code and bounds Timer3 service spacing from two physical runs. The service markers leave clock independence and individual event latency unresolved.

## Autonomous controller behavior

High-confidence decompilation shows:

| Recent watchdog reset count | Action |
| ---: | --- |
| `0` or `1` | step frequency/DDR up |
| `2` or `3` | hold |
| `4+` | step frequency/DDR down |

This logic is driven by a no-progress watchdog on a mining progress counter rather than directly by pool accept statistics.

## Regulator behavior

- firmware writes regulator target values through register `0x21`
- firmware reads output voltage through register `0x8b`
- probe firmware confirmed readable current and power telemetry through `0x8c` and `0x96`

## Inferred

- The firmware base likely supports multiple board or regulator populations.
- Runtime settling at specific DDR values can be explained by the MCU's closed-loop search behavior.

## Unknown

- Exact name and version of the RISC-V core
- Full meaning of all PMBus-like device addresses and any hidden rail mappings

## Evidence

- Decompiled MCU control loop shows explicit increment/hold/decrement behavior.
- Voltage-control and telemetry paths are visible in firmware helper calls and confirmed by temporary probe images.

## ASIC control path

The pinned G-2.54 application contains an A4 mode path with shared reset/gating, 16 paired logical A/B setup positions and global mode setup. It stages each valid work frame and issues a global RUN request; ongoing foreground service polls result READY and reads a nonce and 42 proof words when a result is available. A custom image physically reproduced the A4-phase setup and returned a mathematically valid Grin proof for one exact work frame; it remained dependent on earlier stock-compatible startup. These results establish the **firmware-visible** execution interface, not a physical count of engines or memory channels. See the [architecture walkthrough](../reverse-engineering/asic-architecture.md) and [register atlas](../reverse-engineering/asic-register-atlas.md).

Two later bounded tests on distinct live pool work frames did **not** return a proof. The second test retained independent, timestamped I²C witnesses: the custom MCU reached its exact ARM state, received one 260-byte CMD00, returned from the ASIC RUN store (`0x4db90001` at +1.004 s), then published its generic work-run failure (`0x4db80105` at +4.010 and +8.011 s). The latter is a software wrapper status, not an ASIC error code; it does not distinguish a READY poll timeout from another post-RUN failure. No CMD04, ACK, pool submission or accepted share occurred in either test. Original mining was restored on the same host boot after each, with accepted shares advancing. The result establishes a second distinct work launch, **not** a second verified ASIC proof or a custom-mining performance result.

The reconstructed stock host issues a fresh work set when job identity, prepow or difficulty changes, without waiting for a proof from the previous work. The earlier synchronous experimental custom MCU instead waited for READY and parked on a run failure. This was a concrete limit on that version, regardless of whether its latest failure was a timeout. The later roughly five-second CMD03 status cadence and eventual return of the original loader-CRC word were compatible with stock-compatible execution becoming visible again; no reset mechanism or reset cause was independently captured.

Subsequent asynchronous custom firmware and host revisions addressed the synchronous waiting limit and produced several exact-work verified pool-accepted shares in bounded live windows. See the [sustained custom results](../reverse-engineering/sustained-custom-rescue-results.md) for the later evidence and its attribution limits.

The custom A4 foreground also needs to preserve host-facing regulator-bridge service when Linux relies on it for runtime rail checks. A 60-second version without that service produced a post-A4 monitor failure; a separately versioned mailbox-serving foreground retained a valid bridge sample after three distinct work acceptances. The different run conditions prevent a single-cause claim. See the [post-A4 mailbox evidence](../reverse-engineering/post-a4-rail-mailbox.md).

## Raw sensor status and thermal threshold evidence

The original firmware's calibrated ADC path samples two sensor inputs. Its first sample is packed into four decimal BCD nibbles and sent in CMD03 bytes 4–5. The second is compared as a packed word against `0x1650` and `0x1951` in the original protection logic; the hot branch invokes the original clock-control action and requests recovery. Those comparisons are firmware behavior. The inputs' physical locations, temperature units and electrical effect of the clock-control action remain unresolved.

In one bounded nonmining physical probe on 2026-12-04, a custom A4-hook image called the preserved original sensor routines after stock-compatible startup and returned `0x15661561` through the established host-readable I²C result word (sensor 1 `0x1566`, sensor 0 `0x1561`). The original transfer and A4 reply succeeded, and normal mining was restored on the same boot with advancing accepted shares. Subsequent stock CMD03 frames carried changing raw sensor-0 fields, including `0x1432` and `0x1480`. This establishes raw readout in that calibrated startup fixture; it does not calibrate either field to degrees Celsius.

An older custom Linux status decoder treated the two status bytes as a binary integer and chose a plausible decimal scale for a displayed Celsius value. That display is a heuristic, not a verified sensor conversion. Preserve raw BCD and acquisition timestamps when analyzing thermal behavior. The sensor-only result does not qualify a new long-running thermal controller or prove that a custom clock-control call shuts down the hardware.
