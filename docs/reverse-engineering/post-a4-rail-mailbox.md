# Post-A4 regulator telemetry in a custom MCU fixture

Two bounded December 2026 experiments tested whether Linux could continue reading the G22-side regulator bridge after a custom A4 handoff. Both used the stock-compatible early startup and the same configured 2100 MHz DDR, 1480 mV Vddr target and 1060 mV Vcore profile. These are observations of the bridge protocol, not electrical measurements at the ASIC.

| Saved run | Custom MCU behavior after A4 | Observed work and proof | Runtime bridge observation |
| --- | --- | --- | --- |
| Earlier 60-second compatibility run | Did not service the reconstructed `0xc0:0x8b` mailbox in its custom foreground | One exact-work verified ASIC proof, CMD05 acknowledgment and one host-recorded pool acceptance | Two prework samples passed; the monitor later published `sample_failure` and stopped the run |
| Later 60-second mailbox screen | Polled the host command word and serviced the `0xc0:0x8b` request in the custom foreground | Three distinct CMD00/CMD01 work pairs; no CMD04 proof or pool submission within the minute | The same monitor process published a valid cache after A4 and the third work acceptance, then ran until the outer deadline |

The later cache reported a bridge-derived 1060 mV core value, a nonzero DATA0 baseline and a zero-clear transition. This establishes a successful host-visible mailbox exchange in that run. It does **not** independently measure Vcore. The changed MCU image and different test time mean the pair supports, but does not prove, the hypothesis that missing foreground mailbox service caused the earlier monitor failure. The earlier failure was not traced to a particular I²C operation.

The later run was a rail-path screen. Zero proofs in one minute do not establish a loss of ASIC work or a throughput change. The earlier one-proof run cannot establish sustained accepted work. A longer, matched run with exact work/proof and pool receipts is needed before attributing mining performance or reliability to the mailbox change.

The underlying private UART and pool receipts remain in the local project workspace. Public, sanitized independent grades are at `outputs/parallel-engineering/rail-compat-proof-grade-v1/INDEPENDENT_GRADE.json` (SHA-256 `a39af1d679d9e36f88fa3eb6dc5f24bdcbcb453c0a75c69dabacd756e87533ec`) and `outputs/parallel-engineering/rail-mailbox-short-grade-v1/INDEPENDENT_GRADE.json` (SHA-256 `6fa7e57aa209b38df9645dd5f54f39f5f9c78b30d57ddca2e7989055ff342ad1`). The latter grade checks 34 archived files, exact A4 and work framing, generation linkage, monitor timing, actor retirement and the absence of proof/submission events. Both experiments retain stock-compatible startup before custom handoff; neither demonstrates stock-free boot.
