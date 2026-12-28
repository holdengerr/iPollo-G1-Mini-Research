# Where the missing 16 % of proofs go

Offline work, December 27, 2026. No miner or meter was contacted. This corrects test 5 in [performance controls](g22-performance-controls.md).

> The 0.856 figure belongs to the **July** runs. The factory program's 0.85 display factor is close to it, but that does not explain where the proofs go.

Labels: **observed** (counted in saved data), **statistical** (supported by counts, with an error range), **modeled**, **open**. A **graph** is one search attempt. A **proof** is a valid 42-edge cycle found in one.

## Update, December 28, 2026: a larger check

> This replaces answer 6 below for the **native ARM miner**. The older runs stay as recorded. They used other host software.

Fifteen recorded sessions of the native miner with the factory G22 program were solved again on graphics cards: **40,195 different graphs**, 1848 to 2100 MHz. In 35,715 of them the chip's own counter shows that the graph was finished.

| Sample | Finished graphs | Proofs the solver found | Also returned by the chip | Share, 95 % |
|---|---:|---:|---:|---|
| First 8,604 graphs | 7,631 | 185 | 168 | 90.8 % (85.8 to 94.2) |
| Rest of nine sessions | 22,856 | 557 | 508 | 91.2 % (88.6 to 93.3) |
| Six other sessions | 5,228 | 108 | 94 | 87.0 % (79.4 to 92.1) |
| **All** | **35,715** | **850** | **770** | **90.6 % (88.4 to 92.4)** |

- **Every proof from the chip was valid, and the solver found all of them.** (observed)
- **About one proof in eleven is missing, at every clock alike.** (statistical)
- **A lower clock is not shown to lose more.** The first sample suggested this for 1848 MHz (14 of 74 missing against 3 of 111). A test that was fixed in advance failed on new graphs, p = 0.74, and again on the other sessions, p = 1.0.
- **The cause is open.** No damaged or unmatched frame was recorded, but nothing recorded the controller's result queue. A missing proof is not evidence of a computing fault, and nobody has shown that it can be recovered.
- Graphs that a restart or a new job cut off are not in the table. Nobody knows whether the chip finished them.

By clock, all samples: 233 of 263 at 1848 MHz, 21 of 22 at 1872, 34 of 41 at 1896, 139 of 148 at 1920, 258 of 282 at 1980, 85 of 94 at 2100.

The ranges treat each proof as independent. Drawing whole sessions again gives 88.3 to 92.6 %. All sessions come from one miner. The solver itself found as many proofs as theory expects (1.00 ± 0.07), so a small loss of its own would not show.

## Answer

1. **The shortfall is real, but +19 % is only its arithmetic ceiling.** The graph counter and the 1-in-42 expectation both hold up.
2. **It is not specific to a run, clock setting or month.** July gives 0.856 ± 0.021 unique result frames per expected proof. June, with other clocks and an older host, gives 0.867 ± 0.018. (statistical)
3. **The factory host software already assumes it.** Its hashrate display multiplies graphs by a fixed 0.85. (observed in the binary. That the maker measured this loss is an inference)
4. **The pool and host account for about 1.6 of the 16 points.** The rest is lost before the host sees a valid new frame.
5. **Some proofs are certainly lost in the chip or its controller.** We re-solved saved work on a graphics card and found proofs that the miner never returned.
6. **The re-solve explains only part of the gap.** It puts factory loss at about 6 % (95 % range 3 to 11 %). The counts say 14 %. The two disagree by about 2.7 standard errors, and that is not resolved.

## Is the expected number right?

| Question | Finding | Status |
|---|---|---|
| What does `0x41000040` count? | Finished graphs. Returned nonces advance at the same rate, 1.55 to 1.62 per second against 1.555 | Observed |
| Are hung graphs counted? | Probably not. Each watchdog reset costs 2.010 ± 0.020 counts, which matches the dead time alone | Statistical |
| Is work repeated after a reset? | No. The top 16 bits of the nonce change, so the graphs are new | Observed |
| Graphs cut off by a job change? | Not counted, as far as the rates can show | Statistical |
| What is `0x41000044`? | Graphs in a window of about 120 s. It must not be summed | Observed |
| Bad readings? | 12 counter jumps in 10,128 sample pairs, bridged from their neighbours | Observed |
| Is 1 in 42 right? | Yes in theory for a graph with as many edges as nodes per side. An independent test set gave 237 proofs in 10,000 graphs, or 0.995 ± 0.065 of the expectation | Statistical |
| Does every proof earn a share? | At difficulty 1, yes. June records show difficulty 1. **July did not record it** | Partly open |

A graph can hold two proofs. If the chip returns only one, that costs at most 1.2 %. One such case was seen on custom firmware.

## The 19 runs

All ran at 1480 mV Vddr target and 1060 mV Vcore. The controller firmware was a factory image with changed clock values. Clocks are the two register values, where 175 means 2100 MHz DDR. "Coverage" is the part of the run with usable counter readings.

| Run | Clocks | Min | Coverage % | Graphs | Resets | Expected proofs | Frames received | Repeats | Unique valid | Accepted | Rejected | Other | Unique ÷ expected |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| clean-only-qualification | 175 / 315 | 25.0 | 98.5 | 2,496 | 42 | 59.4 | 95 | 47 | 48 | 48 | 0 | 0 | 0.81 ± 0.12 |
| confirm-primary-b0-4h | 176 / 315 | 230.0 | 100 | 22,932 | 408 | 546.0 | 630 | 154 | 476 | 468 | 2 | 6 | 0.87 ± 0.04 |
| fallback-primary-ae | 174 / 315 | 29.9 | 100 | 2,976 | 42 | 70.9 | 117 | 69 | 48 | 47 | 0 | 1 | 0.68 ± 0.10 |
| fallback-primary-af | 175 / 315 | 29.9 | 100 | 2,996 | 42 | 71.3 | 121 | 53 | 68 | 64 | 2 | 2 | 0.95 ± 0.12 |
| fallback-primary-b0 | 176 / 315 | 29.9 | 100 | 2,984 | 52 | 71.0 | 99 | 30 | 69 | 69 | 0 | 0 | 0.97 ± 0.12 |
| fixed-13b-control | 175 / 315 | 29.9 | 100 | 3,006 | 38 | 71.6 | 71 | 13 | 58 | 58 | 0 | 0 | 0.81 ± 0.11 |
| matched-a-control-r1 | 175 / 315 | 34.9 | 100 | 3,509 | 45 | 83.5 | 101 | 17 | 84 | 81 | 2 | 1 | 1.01 ± 0.11 |
| matched-a-control-r2 | 175 / 315 | 34.9 | 100 | 3,486 | 52 | 83.0 | 124 | 53 | 71 | 70 | 0 | 1 | 0.86 ± 0.10 |
| matched-b-primary-only-r1 | 176 / 315 | 34.9 | 100 | 3,454 | 72 | 82.2 | 104 | 44 | 60 | 59 | 0 | 1 | 0.73 ± 0.09 |
| matched-b-primary-only-r2 | 176 / 315 | 34.9 | 100 | 3,501 | 55 | 83.4 | 139 | 77 | 62 | 61 | 0 | 1 | 0.74 ± 0.09 |
| matched-c-2112-r1 | 176 / 316 | 35.0 | 100 | 3,454 | 75 | 82.2 | 113 | 44 | 69 | 67 | 0 | 2 | 0.84 ± 0.10 |
| matched-c-2112-r2 | 176 / 316 | 34.9 | 100 | 3,475 | 63 | 82.7 | 101 | 33 | 68 | 67 | 0 | 1 | 0.82 ± 0.10 |
| stock-2100-baseline-retry3 | 175 / 315 | 24.9 | 100 | 2,488 | 40 | 59.2 | 95 | 40 | 55 | 53 | 0 | 2 | 0.93 ± 0.13 |
| sweep-13a-r1 | 175 / 314 | 29.8 | 100 | 2,986 | 45 | 71.1 | 123 | 58 | 65 | 63 | 1 | 1 | 0.91 ± 0.11 |
| sweep-13a-r2 | 175 / 314 | 29.9 | 99.4 | 3,006 | 42 | 71.6 | 97 | 35 | 62 | 62 | 0 | 0 | 0.87 ± 0.11 |
| sweep-13b-r1 | 175 / 315 | 29.9 | 100 | 2,969 | 54 | 70.7 | 84 | 32 | 52 | 50 | 1 | 1 | 0.74 ± 0.10 |
| sweep-13b-r2 | 175 / 315 | 30.0 | 100 | 3,000 | 45 | 71.4 | 89 | 30 | 59 | 59 | 0 | 0 | 0.83 ± 0.11 |
| sweep-13c-r1 | 175 / 316 | 29.9 | 100 | 2,994 | 42 | 71.3 | 98 | 29 | 69 | 69 | 0 | 0 | 0.97 ± 0.12 |
| sweep-13c-r2 | 175 / 316 | 29.9 | 99.3 | 2,983 | 46 | 71.0 | 76 | 16 | 60 | 59 | 1 | 0 | 0.85 ± 0.11 |
| **All 19** | | **789** | | **78,695** | **1,300** | **1,873.7** | **2,477** | **874** | **1,603** | **1,574** | **9** | **20** | **0.856 ± 0.021** |

Accepted ÷ expected is **0.840 ± 0.021**. The 19 yields scatter no more than chance allows (chi-squared 13.1 for 18), so one constant yield fits them all.

**How frames were recovered.** The files hold no frame count. The host's running average is saved to 14 digits, and only certain frame counts can produce such a number. The smallest one that fits agrees with accepted + rejected + repeats, plus 0 to 7, in every run. "Unique valid" is frames minus repeats. "Other" is the remainder: pending, stale or suppressed.

**Not recorded in these 19 runs:**

- host software version
- pool difficulty
- number of jobs sent (acknowledgements exist as a stand-in)
- nonces and proofs, so **no proof can be independently verified**
- shares submitted, as a direct count
- damaged serial frames and link resyncs
- READY events, and anything about the controller's result queue

## What the yield follows

| Factor | Correlation with yield | Probability by chance |
|---|---:|---:|
| Resets per minute | −0.27 | 0.26 |
| DDR clock | +0.07 | 0.78 |
| Second clock | −0.03 | 0.92 |
| Repeated frames per graph | −0.37 | 0.12 |
| Job acknowledgements per minute | −0.42 | 0.07 |
| Duration | +0.13 | 0.58 |

None is significant. Job changes come closest, and six factors were tried, so treat it as a hint. Host version, serial resyncs and difficulty cannot be tested because they were not recorded.

The nine June sessions ran at 1848 to 1896 MHz: 2,397 unique frames against 2,764.7 expected. The longest, 15 hours, gives 0.860 ± 0.021. Almost half of its transmissions arrived damaged, yet its yield matches July. Resending appears to recover most damaged frames.

## Re-solving the miner's own work

Saved headers and nonces identify the exact graphs the chip worked on. We solved about 11,400 of them with an independent solver.

| Set | Graphs | Returned proofs the solver confirmed | Proofs never returned | Implied yield |
|---|---:|---:|---:|---:|
| Factory, up to the last return in each job | 3,221 | 196 of 196 | 5 | 0.93 ± 0.03 |
| Factory, 166 whole jobs | about 7,020 | 128 of 128 | 16 | 0.94, 95 % range 0.89 to 0.97 |
| Custom (December 4), up to the last return | 1,748 | 133 of 133 | 9 | 0.79 ± 0.07 |

- The two factory sets overlap, so they are not independent.
- In the whole-job set, some of the 16 were probably never tried, because an unseen reset had moved the chip to other nonces. The range comes from a model that allows for this. Without it, the yield is 0.89.
- That set also held few proofs to begin with: 144, against 167 expected (1.8 standard errors low). In those jobs, chance explains much of the shortfall.
- Custom and factory yields differ by about 2 standard errors. That is a hint, not a finding.

**Ruled out:**

- **Hangs on graphs that hold a proof.** This would hide losses, because a hung graph is not counted. In 33 located or bracketed hangs, only 2 could have been on an unreturned proof. Chance predicts 6. Explaining the gap would take about 12 at July's reset rate, and more at June's.
- **A fixed blind spot.** 5,586 returned edge numbers are spread evenly over the whole range, and so are their graph nodes.

## Size of the opportunity

| Loss | Share of expected proofs | Evidence | Can it be recovered? |
|---|---:|---|---|
| Rejected, stale, pending or suppressed at host and pool | 1.6 % | Observed | Partly. At most +1.8 % shares |
| Result still queued when a new job clears the queue, or a double acknowledgement retires an unsent result | 3 to 4 % at most | Modeled from code and timing | Yes in firmware, if it happens |
| Proof missed in the chip or controller | 6 % (3 to 11 %) on factory firmware, including any queue loss above | Statistical | Unknown |
| Rest of the gap | about 8 ± 3 % | Open | Unknown |

- **Shown to be recoverable today: nothing beyond part of the 1.6 %.**
- **Plausible with host and firmware changes alone: up to about +7 %.** This adds the first two rows, and the second is a model.
- **Ceiling: +19 %.** This needs every missing proof back. The steady yield and the factory's own 0.85 suggest that part of it is a design limit.

The mining algorithm and proof checks need no change for any of this.

## What to record next

The smallest set that would close the account:

1. **Every work frame sent**, with full header, start nonce and time. This matters most. With it, any missed proof can be found offline.
2. **Every valid result frame**, with nonce and receive time.
3. **`0x41000040` at the start and end of each job, and at each reset.**
4. **In the controller, per job:** READY events, results queued, first complete sends, results retired, and results cleared by a new job. Split the last two into sent and never sent.
5. **At the host:** damaged frames, submissions, and accepted, rejected and stale replies with difficulty.

**Best single test: replay the missed graphs.** Send the known missed header and nonce pairs to the chip about ten times each, mixed with graphs it did solve. This needs no pool.

- Always missed: a limit of the chip's design.
- Sometimes found: a timing or delivery loss, so possibly recoverable.

**Cannot be recovered from old files:** controller queue events, READY events, per-reset graph counts, July difficulty, and the work frames of jobs that were never saved.

## Sources

- [Cuckoo Cycle reference implementation](https://github.com/tromp/cuckoo/blob/master/README.md): cycle odds
- [Cuckoo Cycle paper](https://eprint.iacr.org/2014/059.pdf)
- [Grin forum on graph rates](https://forum.grin.mw/t/on-cuckarood29-graph-rates/5600): the term "fidelity" for the share of proofs a solver finds
- [c32miner fidelity test](https://github.com/holdengerr/c32miner): the 10,000-graph test set
- [Proof delivery ledger](custom-proof-delivery-ledger.md) for custom-run accounting, which is not repeated here

Scripts and results are in the project workspace under `outputs/parallel-engineering/g22-proof-yield-v1/`.
