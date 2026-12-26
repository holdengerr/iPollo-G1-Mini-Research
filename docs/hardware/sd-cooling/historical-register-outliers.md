# One recurrent readout across seven register fields

Across 10,479 saved samples in 28 historical clock-experiment CSV files, the exact word 0x02d9cacd appeared 15 times in ten files. All 15 rows had guard status ok. The safety guard assessed operating conditions and did not certify individual fields.

| Field | Exact occurrences |
|---|---:|
| Work counter | 5 |
| Reset count | 3 |
| Progress | 3 |
| Primary clock setting | 1 |
| Direct counter | 1 |
| Unchanged progress count | 1 |
| Governor countdown | 1 |

For the three affected reset samples, the immediately preceding and following values were 34 and 34, 49 and 49, and 23 and 23. Counting positive deltas alone would turn these isolated spikes into millions of apparent resets. Break counter intervals at suspect samples. Preserve the raw observation and do not substitute a value. The watchdog field was masked to eight bits and is excluded from exact full-word comparisons.

The historical collector selected nine output lines containing a value and assigned them in request order. A rearrangement alone cannot create a new number. No successful raw response envelopes were found for the affected matched samples. Without the raw lines we cannot test substitutions or ordering. Even a correct printed address labels the host request and does not authenticate the response. Retain the request, raw reply, transfer result, ordering and monotonic timestamps together in future acquisitions.

This pattern does not identify a cause, establish an error rate for the bus, or explain the separate repeated response observed during the cooling-only SD boot. It gives no evidence for a change in accepted work.
