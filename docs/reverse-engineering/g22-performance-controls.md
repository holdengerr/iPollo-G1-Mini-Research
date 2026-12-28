# G22 performance controls: what limits mining and what to test next

Offline work, December 2026. No miner or meter was contacted. Sources are the saved July clock runs (10,470 register samples over 16.8 hours), saved June results, six saved custom-firmware runs from December 4, and the four different factory MCU images.

Labels: **measured** (computed from saved hardware data), **code** (read from factory instructions), **inferred** (fits the evidence, not proven), **open**.

## Main results

1. **The G22 hangs about 1.5 times a minute, always at the same point.** The hang is at step 13 of its work cycle. Only a gate reset clears it. (measured)
2. **The custom firmware tested on December 4 took 12.6 s to notice a hang. Factory firmware takes 0.6 s.** In a simple model this left the custom engine working only about 65 % of the time, against 98 % with factory timing. The fix is a small software change. (delay measured, percentages modeled)
3. **Graph rate follows the "DDR" clock setting. It did not respond to the second clock setting** over the small range tested. Lowering the second one may save power at no cost. (measured, saving is open)
4. **The chip counts its own graphs.** Ten minutes of that counter gives the rate between hangs to about 0.2 %, or about 1 % with hangs included. Ten minutes of shares gives about ±22 %. (measured)

## Ranked tests

| # | Test | Where | Expected result | Confidence |
|---|---|---|---|---|
| 1 | Detect hangs faster in custom firmware | `PROGRESS_SAMPLE_INTERVAL`, rescue limit | About 1.5 times the working time of the December 4 build | High |
| 2 | Use the graph counter as the score for every other test | read `0x41000040`, `0x41000044` | Results in minutes, not hours | High |
| 3 | Lower the second clock at fixed DDR clock | `0x40000120` | Same graph rate, lower wall power | Medium |
| 4 | Reset sooner when the hang is at step 13 | factory-style watchdog | +0.8 to 0.9 % | High for the cause, medium for the gain |
| 5 | Find where one in six expected proofs goes | Replay known missed graphs, then full event counts | +19 % is the ceiling. Only about +2 % is directly observed as host or pool loss | Loss is measured, most of the cause open |
| 6 | Reduce the hang rate itself | DDR clock and voltage targets | At most about +3 % | Medium |
| 7 | Change the trimming settings | `0x4100001c`, `0x41000020` | Unknown, could trade speed for proofs | Low |
| 8 | Change A/B timing words | `0x4010xxxx`, `0x4110xxxx` | Unknown | Low, do not test yet |

Details for each follow.

### 1. Faster hang detection in custom firmware

**Evidence.** Every graph raises the nonce by 16, and every rescue adds 1 to its top 16 bits. A returned nonce therefore says when the engine was last restarted. In 38 same-job proofs that followed a restart, 28 date it to 12.4–12.7 s after the job was sent, and most others to about 16.8, 18.9 or 25.3 s. Those are steps of 2.1 s, which is the build's sampling interval (131,072 loop turns, about 16 µs each). The limit is six equal samples: 6 × 2.1 = 12.6 s.

A build with half the interval should restart at 6.3 s. The one usable proof from that run says 6.4 s.

A restart at 12.6 s means the job was already hung when it began. Sending new work does not clear a hang, and it also resets the watchdog count. A build with no rescue returned no proofs from 54 jobs in 20 minutes.

| Watchdog | Time working (modeled) | Jobs that begin hung |
|---|---:|---:|
| None | 0 % | nearly all |
| 12.6 s, December 4 build | 65 % | 30 % |
| 12.6 s, plus a gate reset at every new job | 78 % | 0 % |
| 0.6 s, factory timing | 98 % | 2 % |

The model uses 1.88 hangs a minute and 5–30 s jobs. Proofs from the first three runs suggest 42 % of jobs began hung (30–54 %), so the model may be slightly kind to the old build.

**Change.** Sample about every 0.1 s (`0x1800` turns at the old loop speed), or better, use a calibrated timer. Two other limits must change with it:

- **Three rescues per job, then a permanent stop.** With fast detection, about 11 % of 60 s jobs would exceed three. Limit rescues per minute instead, and keep a stop for a hang that a reset does not clear.
- **`MAX_TURNS = 0x40000000`.** At 16 µs a turn, the main loop ends and stops the engine after about 4.8 hours.

**Limits.** The turn time comes from the December 4 builds. Newer builds may differ and must be timed. The December 4 build also lost proofs for other reasons, so 1.5 times the working time is not a promise of 1.5 times the shares.

**Qualify.** Run old and new intervals in alternating 20-minute blocks. Record graph count, rescues with the step number, and proofs. Pass: over 95 % of the unhung graph rate.

### 2. Graph counter as the score

| Register | Meaning | Evidence |
|---|---|---|
| `0x41000040` | Running total of finished graphs | Rate 1.72/s. Nonces from custom runs independently give 1.745/s |
| `0x41000044` | Graphs in the last 120 s, counted by hardware | 19 runs fit a period of 119.90–120.16 s |
| `0x41000034` | Length of that period: 93,750,000 | Equals 120.000 s at 200 MHz ÷ 256 (inferred) |
| `0x41000030` | Step within the work cycle, not a count | See the table below |

`0x41000044` is also sent to the host. When it is at least 120, factory firmware puts it in bytes 183–184 of each result frame, so any host can read it with no register access.

| Step | Share of time | | Step | Share of time |
|---|---:|---|---|---:|
| 2 | 5 % | | 13 | 5 % |
| 5 | 27 % | | 16 | 5 % |
| 7 | 47 % | | 18 | 4 % |
| 11 | 7 % | | 0, 15, 20, 22, 23 | 1 % |

Steps 5 and 7 take three quarters of each 0.58 s graph. They are probably the two halves of edge trimming (inferred).

**Limits.** The 120 s value reads low when a hang falls inside its window. The archived register reads contain a few impossible values, so reject outliers. Graph rate misses proof losses (test 5), so confirm any winner with accepted shares.

### 3. Second clock

**Evidence.** Three clock blocks share one layout: gate, control `0x33000000`, value.

| Block | Set by | Value at the 2100 profile | Role |
|---|---|---:|---|
| `0x40000100`–`108` | Application | 175 | Printed as "DDR" = value × 12 MHz |
| `0x4000010c`–`114` | Loader | 200 | G22 processor and timers, 200 MHz (inferred from measured timer rates) |
| `0x40000118`–`120` | Application | 315 (= 1.8 × DDR value) | **Compute clock candidate**, not proven |

So software can set the two clocks separately. Only the DDR one has shown an effect on speed:

| DDR value, second value | Graphs/s between resets |
|---|---:|
| 174, 315 | 1.7035 ± 0.0046 |
| 175, 314 | 1.7205 ± 0.0009 |
| 175, 315 | 1.7190 ± 0.0011 |
| 175, 316 | 1.7207 ± 0.0013 |
| 176, 315 | 1.7251 ± 0.0012 |
| 176, 316 | 1.7237 ± 0.0021 |

From 1848 to 2100 MHz the rate rose about 11 % for 13.6 % more clock. Both clocks moved in that comparison.

**Qualify.** Hold DDR at 175 and all voltages. Step the second value 315, 305, 295, 285, 270, then return to 315. Take 10 minutes each with graph count, hangs by step, and wall power. Stop if hangs double, or if the graph rate drops more than 1 %. Set the value with the factory gate, control, value order, not a lone write. The range so far covers only 0.6 %, so a drop at larger steps is quite possible.

### 4. Reset sooner at step 13

Factory firmware samples every 0.1 s and resets after six equal samples. If a hang at step 13 causes each reset, each of the last levels should hold 32.8 samples. Step 13 shows 32, 32 and 35 at levels 3, 4 and 5. All other steps together show 11 at level 4 and 1 at level 5.

Healthy graphs almost never stay at step 13 for 0.3 s. Resetting there after three equal samples would save 0.3 s per hang. Each hang now costs about 1.2 s: the 0.6 s wait plus the lost graph. Keep the six-sample rule for all other steps.

### 5. Missing proofs

On average one graph in 42 holds a valid proof. Across 19 runs that predicts 1,874 proofs, and 1,574 shares were accepted: **84 ± 2 %**. Rejected shares are too few to explain it (2 against 468 accepted in the 4-hour run).

**Updated December 27.** See [where the missing proofs go](graph-normalized-proof-yield.md). The host and pool account for about 1.6 points. The rest is lost before a valid frame reaches the host, at a steady rate that also appears in June. Re-solving saved work shows that the chip or its controller does miss proofs. The best next step is to replay those missed graphs on the chip.

### 6. Hang rate

| DDR value | Hangs per minute |
|---|---:|
| 174 | 1.43 ± 0.19 |
| 175 | 1.47 ± 0.05 |
| 176 | 1.81 ± 0.06 |

A 0.6 % clock step raises hangs by 23 % (4 standard errors). That looks like a timing margin running out, so DDR above 2100 MHz gains little at the present voltages. Early runs at 184/331 with 1480–1560 mV had 30–42 resets a minute and did almost no work.

Which voltage controls the margin is open. Any voltage test needs its own review, volatile targets only, and all protections kept.

### 7. Trimming settings

| Register | Grin | MWC |
|---|---:|---:|
| `0x4100000c`, `0x41000010` | 1, 1 | 0, 0 |
| `0x41000018` | 8 | 7 |
| `0x4100001c` | 25 | 30 |
| `0x41000020` | 1,048,576 | 524,288 |
| `0x41000014` | 1000 | 1000 |
| `0x41000080` (cycle length) | 42 | 42 |

Grin uses 32-bit graphs and MWC 31-bit, and `0x41000020` doubles with graph size. It may be an edge limit, and `0x4100001c` may be a round count (both inferred). If so, they trade speed against missed proofs, which could connect to test 5. Do test 5 first. Then change `0x4100001c` by one step only, in a build that can restore the factory value.

### 8. A/B timing words

All four factory images program the 16 A/B positions with the same values, on the Mini and the full-size G1. Values do not change with frequency, and firmware never reads them back, so any training is done by hardware or not at all.

The words split into four equal parts in several groups. That fits 16 positions with 4 lanes each, 64 lanes in total. Press reports describe the chip as having 64 cores and a 1024-bit internal network. At 1024 bits, the maker's 2.27 Tb/s works out to 2.2 Gb/s per bit, close to the DDR label. **Sixteen 64-bit memory channels is therefore the leading model, but it is unproven.** No field has a confirmed name, so there is no safe way to choose a new value.

## Factory firmware comparison

| Image | Default clocks (DDR, second) | Low-bin board clocks | Other difference |
|---|---|---|---|
| V240, Mini and G1 | 150, 270 | 133, 239 | MWC cycle length 255 |
| G-2.54, Mini and G1 | 150, 270 | 135, 243 | MWC cycle length 42 |

Memory setup is otherwise the same in all four. V241, V244, V249 and V252 carry copies of these files. There is no hidden faster memory profile in them.

## Temperature

The two sensor words are packed **decimal** digits. The older host software divides them as hexadecimal, so its "57.84 °C" is really the digits 1698. All 9,724 archived host readings fit this.

| Step | Detail |
|---|---|
| Read | Four 10-bit samples from `0x41200010` or `0x41200030` |
| Convert | digits = 10 × (0.0976 × (sum − baseline) − 173.0) |
| Trim | Four bytes from EEPROM `0xa0`: subtract the first of a pair, add the second, in whole degrees |
| Protect | Second sensor: stop clocks at 1951, release below 1650 |

**Likely scale: °C = digits ÷ 10 − 100** (inferred). A cooled chip reads about 1200, which gives 20 °C. Hashing at 1680–1690 gives 68–69 °C, and the factory stop is 95.1 °C.

This matters for cooling. The old host's 70 °C full-fan limit corresponds to digits 1B58, which lies above the factory stop at 1951. **That limit could never act before the chip stopped itself.** The same software's fan ramp starts lower, at 55, so cooling still increased with load. Check the scale once with a thermometer on a cold, unpowered-then-started unit before using it as °C.

Both sensors share one baseline, summed from both. A difference between the two sensors is therefore not evidence of a hot spot.

## Public sources

| Claim | Source | Status |
|---|---|---|
| 22 nm, own memory chip, up to 2.27 Tb/s | [Nano Labs F-1](https://www.sec.gov/Archives/edgar/data/1872302/000119312522185115/d33263df1a.htm) | Maker statement about Cuckoo 1.0 |
| Maker designed a 38 nm memory chip | Same filing family | Not tied to the G22 by name |
| First generation uses "FPU-2D", production from May 2020 | [Laoyaoba, March 2021](https://jiweipreview.laoyaoba.com/html/share/news/776660?news_id=776660) | Maker statement |
| 64 cores, 512 Mb on-chip SRAM, 1024-bit network, about 2 Tb/s, under 100 W | [TechWeb](http://www.techweb.com.cn/it/2020-10-28/2808656.shtml), [Sohu](https://www.sohu.com/a/428226315_166580), October 2020 | **Seen only in search summaries.** Neither page would open |
| 64 MB SRAM, eight passes per trimming round | [Grin forum](https://forum.grin.mw/t/ipollo-nano-labs-nasdaq-filling-and-grin-outlook/9852) | Expert estimate, not the maker |

No patent, register manual or memory interface document for the G22 was found.

## Still open

- Whether the second clock drives compute, and how far it can drop.
- Why step 13 hangs.
- Why about 14 % of expected proofs never reach the host. See [where the missing proofs go](graph-normalized-proof-yield.md).
- What `0x33000000` and the loader's `0x40000080 = 0x64313` divide.
- The physical meaning of the A/B positions.

Analysis scripts and outputs are in the project workspace under `outputs/parallel-engineering/g22-performance-v1/`.
