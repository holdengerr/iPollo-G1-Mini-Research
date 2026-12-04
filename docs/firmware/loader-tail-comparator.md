# G22 loader tail comparator

Two controlled transfers on December 4, 2026 examined whether the G1 Mini's G22 could visibly execute replacement loader instructions after the host's stock-compatible loading sequence. Resident stock application startup had been observed in earlier tests of that loading sequence; these two runs did not independently capture the earliest startup instructions. They do **not** establish a stock-free boot.

## What was changed

The first, compact source-owned loader used a stock-shaped entry jump to a short, register-only sequence designed to construct `0x7394e265`, store it to the host-readable loader-code reporting word at `0x4f000208`, and park. Its pre-release reads matched the intended words at `0x1000` and `0x1f000`. After the release request, all four native reporting words and a separate fixed read of `0x4f000208` were literal `0xdeadbeef`. That outcome establishes no attributable publication; it does not prove that the core failed to fetch the code.

The comparator retained the pinned stock loader through its clock, controller and checksum setup. It changed only the 20-byte tail at code addresses `[0x14c2, 0x14d6)`, replacing the stock application jump with a store of `0x72d18b64` to the same reporting word and a self-loop. The host verified six aligned words from `0x14c0` through `0x14d4` before requesting release, covering every changed byte. The retained stock loader publishes the app-code checksum and loader-data checksum before reaching the patch.

## Physical observation

In one bounded comparator attempt, all six pre-release words matched. Native readback after the release request returned:

| Reporting word | Value | Interpretation |
| --- | --- | --- |
| App code | `0xadd386f2` | Matches the transferred small app's prepared checksum and the retained stock loader publication path. |
| App data | `0x2ec733c1` | Same as the original stock reporting value. The patched loader never handed off to the app, so this does not establish fresh app execution. |
| Loader code | `0x72d18b64` | The distinct patched-tail marker, replacing its normal checksum slot. |
| Loader data | `0xfe5b9c7a` | Matches the retained stock loader publication path. |

A separate, fixed host read of `0x4f000208` returned `0x72d18b64` about 178 ms after the native loader process retired. This supports visible publication by the patched tail after the retained stock prefix. Native exit status was 1 because the live quartet differed from the prepared quartet in two slots: the deliberately replaced loader-code word and the app-data word, whose producer and freshness were not established. The status must not be read as a failed transfer without the individual readbacks. The release transaction also logged `ENXIO`, yet the marker was visible. That errno alone is therefore not a reliable execution verdict for this fixture.

The original firmware was loaded afterward. Its genuine checksum quartet and independent original reporting word returned, and two settled stock-service checks 63 seconds apart showed one UART owner, connected Stratum, the original 2100 MHz DDR setting, measured 1060 mV core, fresh rail telemetry and accepted shares advancing 9→13. The DDR 1480 mV figure remains a configured target, without an independent voltage measurement.

## Limits and next discriminator

The positive comparator qualifies a loader-context reporting path after the *retained stock setup*. It does not isolate which clock or controller write was necessary, establish that the compact source loader fetched or failed to fetch, show retirement of the marker store or park, or exclude resident stock code before transfer. The compact source transfer wrote 157 payload words; the comparator wrote 1,424, with a roughly 359 ms difference in host actor time. Transfer span and timing therefore remain confounders.

A held offline control preserves the compact source entry instructions and marker while padding unreachable code and unused loader data to the comparator's transfer spans and verifying every executing word before release. Its physical outcome is unknown. If that matched-span control still publishes no marker, a subsequent one-variable comparison can examine stock-derived setup within the same transfer envelope. No memory-channel count, ASIC engine count or mining performance conclusion follows from these loader tests.

The local raw evidence is retained in the project archives `loader-entry-v1-20261204-125453z` and `stock-tail-comparator-v1-stockon-v2-20261204-132019z`, with exact image hashes, native transcripts, independent reads and restoration receipts. This public page reports the reviewed observations without publishing experimental firmware or device access details.
