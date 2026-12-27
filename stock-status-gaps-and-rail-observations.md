# Status gaps, fan demand and regulator observations on one G1 Mini

## Physical observations on December 27, 2026 UTC

The internal firmware used the Lua reader with SHA-256 5908f0639cdc238981d08419ae08f1957d96ba04cf6c380143aa72753941efca. The reported DDR setting was 2100 MHz and the core monitor reported 1060 mV. The 1480 mV DDR target was not independently measured.

| Reader interval | New status frames | New valid result frames | Result CRC NACK decisions | Additional pool accepts |
|---|---:|---:|---:|---:|
| 21 seconds | 0 | 2 | 5 | 2 |
| 35 seconds | 0 | 2 | 54 | 2 |

Both windows ended with stale status. Accepts may refer to earlier submissions. In the second window the stats publication advanced 35 seconds while the last status timestamp stayed fixed. Ten of the 54 decisions survived in the rolling diagnostic log. All ten shared the first 32 bytes and outer received and computed CRC values. A CRC-valid result candidate began at byte 71 in each case. Its 186 bytes extend through byte 256. Discarding the first 186 bytes destroys 116 candidate bytes and leaves the last 70 beyond the discard. The alignment fits the reader's 256-byte request size. The retained rows do not identify read boundaries or unique proofs.

Two later records contained CRC-valid eight-byte status candidates entirely within discarded ranges, at bytes 71–78 and 176–183. Neither passed through the normal status handler. The samples show host-side loss of candidate frames. They cannot show whether the MCU omitted other transmissions or whether the discarded values were current or usable. Across 174 resynchronizations 147 had a valid embedded candidate of some type, zero were recovered and 32,364 bytes were discarded. No mining-loss percentage follows.

## Temperature freshness

A subsequent sample had a two-second-old publication, a 60-second-old status and a 42-second-old fan decision. The reader reported missing temperature but retained 57.21 as the control display and requested 50%. Tach indications were 2600, 2625, 2575 and 2575. Fan motion cannot establish die temperature. Only nine new resynchronizations occurred over the enclosing 179 seconds. A large burst is unnecessary for a long gap.

Twelve retained chip-zero samples showed ten five-second intervals and one ten-second interval. Packed digits were 1657–1687. The reader interpreted the last word, 0x1659, as decimal 5721 and displayed 57.21. The next observation 139 seconds later had fresh data but only three additional status frames. The meter postcheck missed its deadline. These observations cannot establish uninterrupted cooling supervision or energy efficiency.

For comparison retain first host read, decode and publication times separately, plus frame and CRC counts, individual sample ages, fan decisions, application outcomes, tachs and accepted difficulty over elapsed time. An independent transmit counter or synchronized wire observation is needed to attribute missing transmissions to the MCU. Keep the protection sensor separate. No corrected reader was deployed for this study.

## Two G22 sensor paths and the installed fan curve

The conversion and fan-demand analysis below comes from firmware reconstruction.

Reconstructed calibration.c, SHA256 8c773a22c00a095ed50a99d86fb45badcfb56d9417a4fd91647ff9336ede28a8. ADC blocks 0x41200000 and 0x41200020 each supply four masked ten-bit startup readings. Their combined sum minus 4096 is a shared baseline. For each channel subtract that baseline from its own four-reading sum. For in-domain differences d, lines 77–109 convert d through binary32 to binary64, multiply by 0.09765, subtract 173, multiply by ten and convert to unsigned integer. Subtract ten times the first trim byte and add ten times the second, then pack the last four decimal digits. Historical trim extraction records five messages with bytes 0,5,0,3 (+50 and +30 counts). These do not establish this boot's trim success. Unsigned out-of-domain arithmetic can still produce decimal digits.

Reconstructed runtime.c lines 168–191 transmit channel 0 high byte first. Channel 1 is local. At packed 0x1951 or higher it requests clock control, protection and rebuild. Below 0x1650 it clears protection. Between these boundaries it retains the prior flag. UART chip index does not select the ADC channel. No proof of physical load removal follows.

### A discontinuity in the installed demand

The installed reader takes the first plausible binary scaling, then lines 847–901 apply the fan curve. Under the observed 50% minimum, 65 target and 70 hard limit with one fresh controlling UART reading and no hotter source, all rows below use the big-endian integer divided by 100.

| Channel 0 packed word | Legacy display | Calculated demand |
|---|---:|---:|
| 0x1572 | 54.90 | 50% |
| 0x1964 | 65.00 | 50% |
| 0x1969 | 65.05 | 50% |
| 0x1970 | 65.12 | 51% |
| 0x1999 | 65.53 | 54% |
| 0x2000 | 81.92 | 100% |

Only the historical 0x1572 example is used here as a captured example. The other rows illustrate the arithmetic. With valid packed digits the next count after 1999 skips the entire 55–99% demand range on this rising segment. Rounding uses floor(50 + 8 × (display − 65) + 0.5) with minimum 50 and hard maximum at display 70. This predicts a decision, not an applied duty, observed crossing or physical temperature.

Keep both sensor identities separate. Preserve existing protections and log the raw word, legacy display, sample age, decision, helper result and tach response. Missing calibration includes sensor placement, thermal lag, baseline drift and the transfer to actual temperature for each path. Establish that relationship with synchronized, independently calibrated reference measurements across conditions and direct channel 1 evidence. A host-only log cannot calibrate the local guard.
## What the G1 Mini regulator can tell us

The onboard ISL68127 can report telemetry before its outputs start switching. A live reply, a configured target and a discharged rail are three different observations. This section analyzes recorded cache data and the published controller specification.

### Can shifting the current samples reconcile the readings?

Five consecutive cache publications on December 27, 2026 UTC reported 1.060 V. The original monitor read voltage, current, output power, input voltage and input power sequentially. Each request had its own lock and nominal 250 ms wait. The cache timestamp covers publication after collection. It supplies no individual conversion times.

| Publication | Current (A) | Calculated V × I (W) | Reported output (W) | Reported input (W) |
|---|---:|---:|---:|---:|
| 1 | 91.9 | 97.414 | 58 | 91 |
| 2 | 52.7 | 55.862 | 99 | 83 |
| 3 | 52.3 | 55.438 | 87 | 113 |
| 4 | 57.4 | 60.844 | 61 | 58 |
| 5 | 51.9 | 55.014 | 68 | 115 |

**Even arbitrary one-to-one reordering within these five samples leaves at least one discrepancy of 26.156 W or more.** Two output readings reach at least 87 W. Only one calculated product exceeds 60.844 W. Matching the sorted lists achieves that lower bound. Thus a simple permutation of these five records cannot reconcile the fields. This does not exclude a sample outside the window, within-cycle load changes, different averaging intervals, stale data, gain errors or a page change. It does not identify a faulty sensor. Input current is synthesized and depends on output calibration, so input power cannot independently arbitrate the difference.

### What each field would establish

The [Renesas ISL68127 data sheet, FN8748 Rev. 2](https://www.renesas.com/en/document/dst/isl68127-datasheet) describes input synthesis on page 16, transport on pages 20–21, configuration on pages 24–26 and telemetry and identity on pages 37–44. Command numbers below are hexadecimal.

| Evidence | Interpretation and limit |
|---|---|
| Device identity | Seven-bit address 60 corresponds to wire bytes C0/C1. Historical firmware supports this candidate. The board strap is unverified. A correctly framed AD block with its four identity bytes is more discriminating than the 98 protocol revision. |
| PAGE (00), one byte | Firmware labels page 0 DDR and page 1 core. Observe the existing page without changing it. Require one exclusive interval free of other page writers including recovery. Equal PAGE values at the endpoints cannot exclude a switch away and back. Leave the other page unknown. |
| VOUT, IOUT, POUT (8B, 8C, 96) | Per-page words in mV, tenths of an ampere and watts. Preserve low-byte-first wire order. Command 21 is a target. The legacy doubled 21 fallbacks at wire 60 and 62 are different devices from wire C0. They cannot establish actual rail voltage. |
| VIN, PIN (88, 97) | Global input quantities. The installed voltage filter excludes 5,000 mV and above, so ordinary 12 V input can appear as unavailable. One surviving field can set aggregate success. Zero and FFFF are discarded. |
| Temperature (8D, 8E, 8F) | 8D is per-page power-stage temperature. Global TMON0 and TMON1 require verified remote-diode setup and wiring. None of the five monitor requests samples these sensors. No G22 junction temperature or independent thermal trip follows. |
| ON_OFF_CONFIG (02), one global byte | Bits 4 through 2 indicate always enabled (000), pin control (101), command control (110) or command AND pin (111). Treat other encodings as unresolved. Only 101 and 111 support a pin veto candidate. Paged OPERATION (01) describes intent. Neither byte proves output state. |
| STATUS_WORD (79) | Either output can contribute. A negated power-good indication or an off indication cannot certify both rails discharged. |

### Next evidence that changes the decision

Prioritize an existing board-specific capture with an identified target, command, acknowledged transfer, exact reply length and bytes, and timing. The recovered tuned G22 mailbox ignores read failure and publishes eight scratch bytes even for a short request. Clearing the command can therefore leave stale data. The untuned read path fixes the device byte at A0. The existing custom runtime accepts only the core voltage request. None provides verified single-byte configuration acquisition.

An independently verified 02 result can rule out a pin veto or justify tracing both enables. A positive candidate still requires known routing, polarity, output sequencing and measured decay on both rails while cooling continues. For power attribution, prioritize synchronized per-field acquisition and a separate calibrated reference. Another aggregate cache sample cannot resolve either decision.
