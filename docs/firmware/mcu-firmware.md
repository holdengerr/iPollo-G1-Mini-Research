# MCU Firmware

This page covers the stock mining-side MCU firmware family, including `Mini-G22` images and loader variants.

## Confirmed

- The mining side uses a separate MCU firmware path from the Linux host userspace.
- Firmware performs regulator configuration and readback through PMBus-like register access.
- Firmware contains autonomous frequency/DDR adjustment logic based on runtime stability signals.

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

- Exact MCU model
- Full meaning of all PMBus-like device addresses and any hidden rail mappings

## Evidence

- Decompiled MCU control loop shows explicit increment/hold/decrement behavior.
- Voltage-control and telemetry paths are visible in firmware helper calls and confirmed by temporary probe images.

## ASIC control path

The pinned G-2.54 application contains an A4 mode path with shared reset/gating, 16 paired logical A/B setup positions and global mode setup. For each valid work frame it stages a register-mapped descriptor, uses a global RUN request, polls result READY, and reads a nonce and 42 proof words. A custom image physically reproduced the A4-phase setup and returned a mathematically valid Grin proof for one exact work frame; it remained dependent on earlier stock-compatible startup. These results establish the **firmware-visible** execution interface, not a physical count of engines or memory channels. See the [architecture walkthrough](../reverse-engineering/asic-architecture.md) and [register atlas](../reverse-engineering/asic-register-atlas.md).

## Raw sensor status and thermal threshold evidence

The original firmware's calibrated ADC path samples two sensor inputs. Its first sample is packed into four decimal BCD nibbles and sent in CMD03 bytes 4–5. The second is compared as a packed word against `0x1650` and `0x1951` in the original protection logic; the hot branch invokes the original clock-control action and requests recovery. Those comparisons are firmware behavior. The inputs' physical locations, temperature units and electrical effect of the clock-control action remain unresolved.

In one bounded nonmining physical probe on 2026-12-04, a custom A4-hook image called the preserved original sensor routines after stock-compatible startup and returned `0x15661561` through the established host-readable I²C result word (sensor 1 `0x1566`, sensor 0 `0x1561`). The original transfer and A4 reply succeeded, and normal mining was restored on the same boot with advancing accepted shares. Subsequent stock CMD03 frames carried changing raw sensor-0 fields, including `0x1432` and `0x1480`. This establishes raw readout in that calibrated startup fixture; it does not calibrate either field to degrees Celsius.

An older custom Linux status decoder treated the two status bytes as a binary integer and chose a plausible decimal scale for a displayed Celsius value. That display is a heuristic, not a verified sensor conversion. Preserve raw BCD and acquisition timestamps when analyzing thermal behavior. The sensor-only result does not qualify a new long-running thermal controller or prove that a custom clock-control call shuts down the hardware.
