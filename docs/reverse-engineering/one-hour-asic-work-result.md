# One-hour ASIC work and result observation

On December 4, 2026, a bounded G1 Mini test kept the stock-compatible early G22 startup and used reconstructed A4 ASIC initialization plus a project-built work and result runtime. The host sent distinct live pool work frames and independently checked each returned Cuckatoo32 proof against the exact dispatched work and returned nonce before submission. The electrical profile remained at the established displayed 2100 MHz DDR setting, configured 1480 mV Vddr target and 1060 mV Vcore baseline.

| Saved observation | Result |
| --- | ---: |
| Host window | 3,600.090 seconds |
| Distinct work frames dispatched and accepted by the MCU | 149 |
| Full result frames with exact ACKs | 57 |
| Proofs independently valid for exactly one saved work generation | 57 |
| Proofs submitted to the pool | 37 |
| Captured pool acceptances / rejects | 37 / 0 |
| Difficulty-weighted accepted work | 37, all at difficulty 1 |
| Valid proofs quarantined locally before submission | 20 |

The accepted-work rate over the **measured host window** was 36.999 difficulty units per hour. Captured acceptances appeared in each successive 15-minute quarter (8, 9, 12 and 8), rather than only at the start of the run. The 20 quarantines comprised 13 stale-height results, five results beyond the same-height grace period and two results for which pool activity changed during validation. The pool did not evaluate those 20 proofs. All 57 frames passed an independent CRC and cycle check against every retained work frame; none was unmatched or matched more than one work generation. The host captured no pool reject, unresolved submission or reconnect in the saved window. Pool responses are captured protocol evidence, not a separately signed pool ledger.

This is a stronger longevity observation than the preceding [ten-minute tests](sustained-custom-rescue-results.md): the same hybrid fixture produced work-bound results and accepted shares throughout a one-hour window. It does not isolate the effect of the reconstructed flat-progress rescue sequence, the 20-second work-replacement dwell, or the host's late-proof policy. Different live challenges and pool timing prevent using the earlier ten-minute rates as a controlled performance comparison. A longer dwell could retain work long enough for a late proof, but it could also delay replacement after a new block height. This one run provides no causal gain estimate for that change.

## Archived stock-path cadence comparison

An earlier, interrupted stock-path observer saved a 50-minute 30.104-second measurement prefix with 127 work assignments, 139 valid result-frame/ACK observations and 110 pool-accepted shares. That is approximately 2.51 work assignments, 2.75 result observations and 2.18 accepted shares per minute. The December hybrid hour had approximately 2.48 work frames, 0.95 verified proofs and 0.62 accepted shares per minute. Similar work-dispatch rates alongside much lower custom result delivery make work-to-proof throughput the leading performance question. The stock aggregate does not recover per-share credited difficulty or prove that its 139 result observations had unique proof identities; the two windows used different dates and live challenges. These are diagnostic counts, **not** a matched hashrate or profitability comparison.

The stock G22 reconstruction queues ASIC results in its foreground loop after clearing READY; an accepted result ACK advances its SRAM result-ring consumer and does not disable later READY polling. The custom hour runtime enters an idle phase after each exact ACK and waits for a new CMD00 before polling READY again. This was a concrete software difference worth testing. A later [20-minute continuation screen](continuation-after-ack-screen.md) observed three distinct second proofs on the same committed work after ACK, but did not demonstrate a material accepted-work gain. Stock's higher result cadence may reflect other work, timing or hardware-state differences. The hour's 20 quarantined valid proofs cannot by themselves bridge the raw accepted-share count gap, even if every one had been pool accepted.

The G22 still used the verified stock loader and early application prefix before the project-owned A4 initializer and work runtime. The result therefore does **not** establish first-code-after-reset control, independent rail or clock initialization, a source-owned loader, or a fully factory-independent appliance. It also does not identify the physical meaning of the 16 paired logical register positions or the progress register's units. No wall power/current was measured, and the configured Vddr target was not independently measured; energy efficiency and profitability remain unknown.

The hour ended on its planned host cutoff. An original-only service restoration first stopped before firmware transfer because a recovery script contained an incorrect pinned manifest digest. The preserved original archive verified; a separately versioned one-line correction admitted it, and the retry restored the genuine original firmware and stock service. Two settled same-boot checks showed connected Stratum, fresh 1060 mV Vcore reporting, the 2100 MHz setting and accepted-share progression. The failed first closeout and successful retry were saved separately. This is same-boot recovery evidence, not cold-boot or storage-repair evidence.
