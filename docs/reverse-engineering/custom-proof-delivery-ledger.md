# Where saved custom proofs were observed and lost

Four archived custom G1 Mini windows allow a phase-by-phase accounting of **host-observed** work and results. They ran under different firmware or host conditions and are not a matched tuning comparison. The watchdog half-interval window ended early on a CMD01 acceptance timeout.

| Saved window | CMD00 dispatched | CMD01 observed | Parsed, independently exact-work CMD04 | Pool submitted | Pool accepted | Valid proofs quarantined by host |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Hybrid hour](one-hour-asic-work-result.md) | 149 | 149 | 57 | 37 | 37 | 20 |
| [Post-ACK continuation](continuation-after-ack-screen.md) | 49 | 49 | 15 | 13 | 13 | 2 |
| [Clock reassertion](clock-control-reassertion-screen.md) | 49 | 49 | 20 | 13 | 13 | 7 |
| [Truncated watchdog screen](watchdog-half-interval-timeout.md) | 34 | 33 | 14 | 11 | 11 | 3 |

Across these **separate** windows, all 106 saved parsed CMD04 frames had one independently verified exact-work match. The host submitted 74 and captured 74 accepted pool responses. It quarantined 32 valid proofs before submission: 20 because the proof's work height was stale, ten because the changed same-height job exceeded the host's work-age grace, and two because pool activity occurred during proof validation. These are observed host-policy dispositions. They do not imply the pool would have accepted the quarantined proofs. Every captured accepted share in these particular archives carried difficulty 1; a raw share count from another run cannot automatically be compared as credited difficulty.

The ten same-height grace quarantines occurred 30.05–60.40 seconds after original work dispatch, but only 0.39–0.58 seconds after the latest logged pool job. Six were also within one second of the **first** visible differing same-height job and within 60 seconds of their original work dispatch. That makes six a bounded *counterfactual submission count*, not six expected accepts. The saved job events omit the original pre-pow and `clean_jobs` or an equivalent invalidation flag, so they cannot establish whether the pool still considered those old jobs valid. The different-height proofs remain stale under the observed host policy.

Several upstream phases cannot be counted. A host `work_dispatch` records enqueuing and flushing a CMD00, not confirmation that all bytes entered the MCU. CMD01 is a parsed host reply. The archives do not count every ASIC READY assertion, every progress value, or completed MCU UART result sends. Sparse host-readable witness samples cannot replace those missing counts. A work item without a saved proof is **not** evidence of a lost proof: one work may yield zero, one or multiple proofs, and work replacement changes exposure time. The 34th watchdog CMD00 lacked an observed CMD01 before capture ended; that single gap does not locate a fault in the host-to-MCU path.

The strongest quantified downstream opportunity is the 32 valid proofs the host did not submit. The lower observed proof cadence remains unexplained: these archives cannot separate legitimate zero-proof work from ASIC result production, MCU transport and host collection. A future diagnostic would need bounded per-generation READY, result-read and transmit receipts paired with the existing host frame ledger. Any policy or timing experiment should preserve exact-work verification, report pool-accepted **difficulty per elapsed time**, and count rejects, stales and recovery. No wall-power sample from these windows supports an efficiency or profit ranking.

A [separate offline verifier and grace-boundary note](offline-batch-verifier-and-grace.md) compares synthetic host validation timing and audits additional saved physical event exports. Its broader counts must not be added to this four-window ledger, because the source selections overlap.
