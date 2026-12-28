# Bounded custom-mining and flat-progress rescue results

Four live-pool tests on December 4, 2026 used a project-built host, lane-one work frames, a timer-serviced G22 application, and the original 2100 MHz DDR / configured 1480 mV Vddr target / 1060 mV core profile. Each test had a separate 600-second host cutoff and up to 64 work generations. The G22 applications still used a stock-compatible early startup prefix. All four tests restored the original miner afterward.

| Test | Host no-proof dwell | MCU difference | Positive work replies | Verified CMD04 | Pool accepts | Valid proofs quarantined |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Extended asynchronous v6 | 12 s | Longer bounds and unambiguous extended witness format | 26 | 0 | 0 | 0 |
| Extended asynchronous v6 | 20 s | Same v6 image | 28 | 0 | 0 | 0 |
| Bounded flat-progress rescue v7 | 20 s | Stock-order rescue after six unchanged sparse progress samples | 27 | 14 | 7 | 7 |
| V7 with late-proof eligibility policy | 20 s | Same v7 MCU; host permits eligible prior-generation proof matches | 25 | 13 | 10 | 3 |

The 20-second v6 host changed only the minimum no-proof dwell from 12 seconds. Its 27 changed-job dispatch gaps were at least 20.04 seconds, confirming that the setting took effect. It yielded no proof. The two v6 runs used different live challenges, so their work counts do not measure a performance gain or loss from dwell.

V7 retained v6's work staging, READY/proof extraction, UART protocol, timer-3 service and thermal guard. On a six-equal-sample trigger while READY stayed low, it called the reconstructed gate-reset helper, cleared READY 20 times, incremented the metadata word at `0x4100002c` by `0x10000`, and restrobed RUN. This follows the original firmware's *transaction order*, while v7 uses its own foreground sampling schedule rather than the original Timer0 timing. The increment advances the upper half of the staged seed word, with possible carry between its upper bytes, while leaving the lane selector unchanged. V7 caps rescues at three per work. An offline exact build and RV32I replay matched the modeled source-owned and stock-prefix v7 transaction traces; those models are not a physical clock or proof-yield measurement.

In the physical v7 run, rescued-state witness words were captured in six generations. The brief direct markers carrying an exact rescue count were not captured, so each such state establishes at least one rescue, not the number. The host captured 14 complete 186-byte CMD04 frames; independent Cuckatoo32 checks validated every one against exactly one retained work frame and its returned nonce. It queued all 14 CMD05 ACKs. Seven current-work proofs were submitted under distinct live work generations and the captured pool protocol returned seven acceptances at difficulty 1, with no rejects or pending submissions. The other seven valid proofs were quarantined: six belonged to older work after replacement, and one matched work whose height was stale. The pool did not evaluate those quarantined proofs. Pool responses are host-captured protocol evidence, not a separately signed pool ledger.

The strict scorer reports **seven accepted difficulty units in 600 seconds**, or **42 per measured hour** for this bounded window. Pool response latency was 120–240 ms. No wall-power/current measurement or standardized outage-to-recovery interval across these runs is available, so energy efficiency and operational profit remain unknown. This is sustained accepted work across several distinct challenges during the ten-minute test, not a long-term reliability or profitability estimate.

The v6 and v7 windows differ in rescue behavior and in their live challenges. Although v7 physically executed rescues and produced substantially more proofs, none of the proof-matching generations had a sampled rescue witness. All accepted proofs followed rescue on earlier generations. **Rescues and accepted work co-occurred in this run**; the records do not prove that a particular rescue caused a particular proof. The original progress register's hardware units remain unknown.

The later host-policy test kept the same v7 MCU image and 20-second dwell. It captured 13 valid exact-work proofs, ACKed all 13, and submitted ten that matched the active work. The pool accepted all ten at difficulty 1 with no rejected or pending submissions: **ten accepted difficulty units in 600.020 seconds**, about **60 per measured hour** for this bounded window. Three valid prior-generation proofs were quarantined: two had stale heights and one exceeded the 30-second same-height grace. No newly eligible late proof was submitted, so the policy change has **no measured accepted-work benefit**. Different live jobs also prevent attributing the seven-to-ten difference to the host change.

In this later run, rescued state was observed on eight generations. On generations 7, 11 and 22, that state preceded the ACK of an exact-work proof from the same generation by 0.224, 2.710 and 3.096 seconds; the pool accepted all three. This establishes the observed order within those jobs, not that the rescue was necessary to produce the proofs. Pool responses remain host-captured protocol evidence rather than a separately signed pool ledger. No wall-power/current measurement is available, so energy efficiency and operational profit remain unknown.

A separate source-owned boot qualification is still required before calling the mining stack fully independent of the factory startup path.

## Minimum number of watchdog restarts

A second check of all 281 and 141 saved witness reads sets a lower bound on completed V7 rescue sequences. The first window had 178 rescued-state timer readings across six of 27 work generations, establishing **at least six rescues in 600.000 seconds**. The later window had 110 such readings plus three direct counter reads. Two reads 243 ms apart showed the same count of two for generation 2. A third showed one for generation 4. Taking the highest observed count for each generation and crediting one where only rescued state was visible gives **at least nine rescues across eight of 25 generations in 600.020 seconds**. These counters advance after the MCU reissues RUN. Sampling can miss further rescues. Neither the interval between reads nor the time before a rescue measures lost work. The separate V8 hour captured only ARM witnesses, so its rescue frequency remains unknown.

## Returned nonce changes across three physical runs

The two V7 runs and V8 hour contain 84 different nonce and proof payloads. For each independently matched origin, compare bytes 242 through 249 of its 260-byte work frame with bytes 4 through 11 of the 186-byte result (zero-based, big endian). The comparison excludes telemetry, framing and CRC. All 20 earlier-origin results differ from every other observed payload. Simple retransmission of a previously recorded payload cannot explain them. The records do not date proof production.

| Returned upper 16 bits minus seed upper 16 bits | V7 initial | V7 later | V8 hour | Total | Pool accepts | Earliest ACK enqueue after origin acceptance |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 6 | 37 | 56 | 34 | 0.57 s |
| +1 | 1 | 7 | 19 | 27 | 19 | 13.76 s |
| +2 | 0 | 0 | 1 | 1 | 1 | 27.50 s |

In all 84 cases the lower 48 bits were 0 to 800 above the seed's lower 48 bits rounded down to a multiple of 16, in steps divisible by 16. All matched seeds were more than 36 trillion increments short of a low-field wrap. A small contiguous advance from the seed cannot explain the high-field changes. The +2 example was accepted under V8 generation 92 with lower offset 48.

V7 and V8 write the first four seed bytes to register 0x4100002c. Recovery adds 0x10000 to its readback before RUN. If readback retains the staged value, each such addition advances the upper 16 bits by one. All three independently witnessed rescued origins with a subsequent result in these records (later V7 generations 7, 11 and 22) show +1. Missing witnesses cannot establish absence of recovery. The returned nonce comes from separate registers. This association cannot count restarts, assign proof origin or establish the effect of rescue on yield.

For a protected direct trial compare this difference with the extraction rescue count on independently matched current work with a unique seed. Keep older-origin cases separate and exclude ambiguous seed assignments. Retain the existing watchdog until that comparison tests whether the association persists. The 20 credits with a changed high field are an observed subset, not incremental credits attributable to recovery.

## Does refresh leave time for a recovery?

For the three archived V7 and V8 runs, retain only current-origin results whose ACK enqueue preceded the next logged pool notification, 28.2 seconds from the selected notification and the stated age from dispatch. These nested counts describe historical results, without applying any refresh or predicting its effect.

| Dispatch age below | Current results | Changed upper field | Changed and accepted | Prior recovery witnessed on current result |
|---|---:|---:|---:|---:|
| 12 s | 25 | 0 | 0 | 0 |
| 16 s | 33 | 6 | 5 | 0 |
| 20 s | 39 | 10 | 9 | 0 |
| 24 s | 46 | 16 | 15 | 3 |

Six of eight additional results in the 12 to under 16 second band had a changed upper field. Five received credit. Marker sampling was sparse and V8 lacks these recovery observations. The absence of a marker cannot establish a recovery-free interval. Retain 12 s as the first direct trial and 16 s as a comparison only after validating lease margins. The longer rows are retrospective. The existing 20 s status deadline still applies.

Interpret direct results using actual MCU turns. For consecutive observed fresh launches A and B, at most B − A low polls can advance the outgoing watchdog. The replacement turn polls the incoming job. Do not subtract every extraction turn because a stalled status can permit a low poll immediately after old-latch collection. With six samples spaced by 131072 low polls, a span below 786432 excludes a first watchdog recovery. Longer spans only establish opportunity. Separate refresh from pool replacement and withhold unclosed windows.
