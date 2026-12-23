# Separating proof age from the latest work dispatch

The [V7 runs](sustained-custom-rescue-results.md) and [V8 hour](one-hour-asic-work-result.md) give a reason to compare **12 and 16 seconds between same-work seed refreshes** after commissioning. Keep prompt replacement on new work and the existing eligibility rules. These historical runs used a different scheduler and cannot estimate the effect of making that change.

## Proofs that arrived just after a new dispatch

All 20 independently matched prior-work proofs across the two V7 runs and the V8 hour reached host ACK enqueue 20 to 50 ms after the latest positive work reply. Every such dispatch followed an ACK and a fresh ARM observation. None immediately followed a changed-job dispatch. Across the same runs the shortest interval for a proof matching the newly dispatched generation was 570 ms. Two of the prior-work proofs received positive pool replies.

Counting each result against the latest command would therefore give new work a spurious burst at the start of a generation. The timestamp separation here is descriptive. Only verification against retained work establishes the match. The evidence does not date READY or show whether an older proof was already waiting at the time of replacement.

## An unchanged-work comparison

For each generation begin counting exposure at the host's positive work reply. Stop at the first ACK enqueue, next dispatch or run end. An older proof also ends exposure because the hybrid returns to its idle phase after ACK. Count a current-work event only when the independently matched generation equals the then-current generation. Split exposure at 12 seconds from dispatch, the timing origin closest to the direct scheduler's issue time.

For the scheduling comparison below, also end exposure at **any** next logged pool job or 28.2 seconds from the latest job notification, whichever comes first. The 28.2-second screen reflects 30 seconds of assignment validity less 1.8 seconds of drain reserve in the direct host. It was applied retrospectively to identify windows relevant to same-work refresh. It is neither a pool rule nor a claim about the hybrid's actual timeout. The screen excludes new notifications even at unchanged height.

| Historical window | Before 12 s, exposure | Exact current proofs / credited | From 12 s, exposure | Exact current proofs / credited |
|---|---:|---:|---:|---:|
| V7 initial, 600.000 s | 162.24 s | 7 / 7 | 123.14 s | 0 / 0 |
| V7 later, 600.020 s | 207.31 s | 4 / 4 | 102.80 s | 6 / 6 |
| V8 hour, 3,600.090 s | 1,360.90 s | 14 / 14 | 989.41 s | 17 / 16 |

Credit here means a host-recorded positive pool reply at difficulty one. The table excludes prior-work matches and timestamps proof events at ACK enqueue. Exposure excludes waits for a new dispatch and cannot measure ASIC duty cycle. In the V8 hour dispatch to positive reply totaled 18.75 s for 149 commands. Even eliminating that entire host-visible interval could reclaim about 0.52% of the hour on a fixed timeline. This does not bound repeated initialization costs after the reply.

In V8, 91 screened generations continued beyond 12 s. Of 17 later current-work proofs, 15 arrived before 24 s, including 14 of the 16 later credits. The ratio of late to early current-work event rates was 1.67. Omitting each five-minute dispatch cohort in turn gave 1.34 to 1.97. This measures sensitivity to omission of one segment. The ratio was 1.44 for changed-job dispatches and 2.20 for initial or post-result dispatches. Without the additional notification and validity screen the counts were 17 in 1,537.96 s versus 29 in 1,384.79 s. Recorded ACKs were over 100 ms from the selected age and notification boundaries. Host timestamps have roughly 10 ms resolution.

The V7 results disagree in direction. In the later V7 window three of six screened late credits had a same-generation rescue witness before ACK. All six came before 24 s. The earlier window had six generations with sampled rescue evidence yet no screened late credits. The V8 hour has no rescue-count coverage. Neither result identifies elapsed time lost to recovery, and no causal rate difference follows from these groups. Later exposure selects work that survived earlier proof arrivals, pool changes and replacement. Different jobs and machine states can change these rates.

## Sensitivity to the time interval

The original candidate interval was 12 to under 24 seconds. V8 yielded 15 current matches and 14 positive replies over 819.48 seconds there. The remaining two later matches came in 169.93 seconds of exposure. Moving the refresh would also change the subsequent work timeline. None of these counts estimates how many credits refresh would save or cost.

Group whole generations by dispatch time in twelve consecutive five-minute cohorts. Draw twelve cohorts with replacement, using the same draw for both age groups. For each group divide total current matches by summed exposure. Divide the 12 to under 24 second rate by the early rate. In 50,000 draws using Python Random(71).choices, the middle 95% ranged from 0.77 to 3.47. Six ten-minute cohorts instead gave 1.12 to 3.21. This instability and the selection of surviving work prevent interpreting either range as a confidence interval for a policy effect.

## Waiting for new work after an ACK

All durations below are seconds from the saved host monotonic event stream. An ACK timestamp denotes host enqueue. ARM denotes the host's read of the exact next-generation marker. These are neither MCU transition timestamps nor measurements of ASIC idle time.

| Window | ACKs with next dispatch | ACK to dispatch, total (median) | ACK to ARM | ARM to next job event | Job event to dispatch | ARM to dispatch when job already seen |
|---|---:|---:|---:|---:|---:|---:|
| V7 initial | 13 | 219.35 (13.70) | 1.33 | 216.11 across 12 | 1.85 | 0.06 across 1 |
| V7 later | 13 | 203.36 (12.27) | 1.40 | 199.89 across 13 | 2.07 | No cases |
| V8 hour | 56 | 642.17 (10.405) | 13.49 | 621.12 across 45 | 7.00 | 0.56 across 11 |

Each row partitions its paired total. In all 12 cases with no pool notification after ARM, a pool job had already appeared since the prior dispatch. The following dispatch took at most 0.06 s from ARM. V8 generation 5 illustrates the other case. Relative to ACK, the observed ARM was at 0.10 s, the job event at 29.62 s and the dispatch at 29.77 s. This comparison consistently uses the host event timestamps. A separate reduction with raw reader-return timestamps can differ by a few milliseconds per observation.

The final ACK in V7 initial and in V8 had no next dispatch. ACK to run end was 7.82 and 15.69 s respectively, of which 7.66 and 15.43 s followed ARM. Those incomplete intervals are outside the table.

**Older results cluster around these waits.** All 20 independently prior-work matches followed a dispatch preceded by a post-ARM job wait. All 19 such matches with another dispatch also preceded another job wait. Waits before and after these matches overlap when they occur in chains. Counting each paired ACK-to-dispatch interval once if it borders a prior-work match gives 193.23 s in V7 initial, 117.35 s in V7 later and 271.52 s in V8. The timestamps cannot identify when the older proof became ready or establish that waiting caused it.

### Why the host waited

The V7 and V8 launchers selected `G1_REQUIRE_DISTINCT_PREPOW=1`. The shared hybrid MCU core switches to idle on a valid ACK and publishes the next ARM marker. Its normal result poll requires the running phase. The [V8 host](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/648985531b13d755eb75c8c668a1a6f76e278f87/experimental/continuous-host/hour-height-aware-dwell40-v1/base_hour_v3.lua#L469-L503) clears current work, waits for the next ARM and tests the latest pre-proof header against the last dispatched one. An identical header fails the outer eligibility check even for a new seed. The 20-second changed-job dwell applies only while current work exists. It cannot explain a wait after current work has been cleared. All 27, 25 and 149 dispatched headers were distinct within their respective runs.

In the direct source a valid ACK retires the matching result slot. The active job remains in place and subsequent foreground turns check READY with work present. The host can issue a fresh seed after the 12-second interval from issue, subject to eligibility, service deadlines and drain limits. ACK itself neither forces a new launch nor requires another distinct header. The direct architecture therefore addresses the observed scheduling restriction in code. Whether useful physical work continues after ACK remains a separate question.

The paired V8 waits span 17.84% of the hour. The program could already have a proof awaiting delivery during a wait. The next measurement should count extractions that follow an observed retirement on the same generation, keeping rescues separate. A new launch after every proof would consume the trial budget and interrupt any work still running.

## Higher heights during active work

Three host logs account for 4,800.11 s. Split each generation at its positive work response, the first later job record and the first higher height. End residence at ACK enqueue, the next dispatch or run end, whichever comes first. Count each second once.

| Hybrid run | Before first dispatch | Dispatch to positive response | Latest logged job | Same height after change | Higher height seen | ACK to next dispatch or end |
|---|---:|---:|---:|---:|---:|---:|
| V7 initial | 0.63 | 3.40 | 298.24 | 13.29 | 57.27 | 227.17 |
| V7 later | 0.63 | 3.36 | 317.47 | 17.56 | 57.64 | 203.36 |
| V8 hour | 0.73 | 18.75 | 2,446.33 | 66.35 | 410.07 | 657.86 |

In **57 intervals** the host recorded a higher height before the old residence ended. Of the 524.98 s after these changes, 519.81 s fell within the first 20 s from dispatch. The hybrid host enforced its minimum dwell even across height changes. Of those intervals, 47 ended at replacement dispatch and ten at ACK enqueue for a current result without pool credit. In V8 alone the corresponding counts were 38 and nine. For the 47 V8 cases the median time from first higher record to next dispatch was 8.84 s. That measure crosses the ACK boundary and overlaps the table.

The direct scheduler can replace on the next eligible turn after the outstanding start has been observed. There is no 20 s dwell to remove there. Measure time from first higher registration to replacement issue and to first observed STARTED. Keep a height advance with no replacement separate, including whether it occurred during drain. This distinguishes late issue from a late observation. Neither observation identifies the exact physical switch time.

## How often could the trial run out of eligible work?

The direct trial gives a new assignment 30 s and reserves the last 1.8 s for draining. A same-assignment seed refresh keeps the original expiry. At the first progress check with at most 1.8 s left, the host freezes further issues. The outer window and combined RUN limit can end a trial sooner.

| Hybrid run | Completed gaps between host `pool_job` records | Median s | At least 28.2 s | First 28.2 s boundary after initial record |
|---|---:|---:|---:|---:|
| V7 initial | 26 | 29.45 | 16 | 59.02 s |
| V7 later | 25 | 29.51 | 15 | 55.59 s |
| V8 hour | 161 | 29.36 | 96 | 35.36 s |

All 127 long gaps began with a job the hybrid dispatched. Exclude the final incomplete gaps. The hybrid records template responses and pushed work through a buffered relay on its host uptime clock. These are historical host observations. They cannot establish pool wire silence, direct admission times or how many direct trials would drain. With a 60 s outer limit the first V7 crossing would already follow the 58.2 s outer drain threshold, even with instantaneous setup.

Of the 657.86 s from ACK enqueue to next dispatch or end in V8, 590.81 s preceded both the first job record after the active dispatch and 28.2 s from the notification selected for that dispatch. A new record before ACK gives zero. Use the assignment active at ACK even when the proof matched earlier work. This screen ignores any earlier revocation or stop. It measures neither recoverable compute time nor proof loss. Check the direct drain reason and actual replacement timings before changing refresh policy. Do not renew expiry on a repeated header or assume a template request forces fresh work.

## Which refresh intervals can the receiver support?

**Drop 24 s from the trial.** The direct host expires at 20,000 ms since receiver initialization or the last valid eight-byte launch status. A fresh launch produces that status before STARTED. The supervisor also limits an outstanding start to 3 s. A tagged temperature, trace, proof, repeated confirmation or internal watchdog restart cannot renew the status timer. A new pool job could cause an earlier launch, but it would no longer be an unchanged-job comparison. The independent hybrid minimum dwell happens to have the same numerical value as this receiver limit.

In a controlled ARM test of the linked host, issue was at 400 ms, status at 450 ms and confirmation at 451 ms. With a synthetic matched temperature reply every 400 ms and health updated separately, the 24 s version still waited at 20,449 ms and failed at 20,450 ms. Under the same inputs the 12 and 16 s versions issued a new seed and recorded their next status at 12,425 and 16,425 ms respectively. These are injected timestamps. No physical duration or throughput follows from this test.

**Use 16 s as the second candidate.** That leaves a nominal 4 s for scheduling and the next status if the prior status arrived promptly. Measure the actual gaps. The independent MCU host lease is in foreground turns and might expire earlier. Its physical margin remains unknown. Never extend either deadline to finish an experiment.

The V8 hour gives 334.69 screened seconds at 12 to under 16 s, with seven current matches and six credits. Another 484.79 s at 16 to under 24 s yielded eight matches and eight credits. Across all windows, 112 generations had positive screened exposure after 12 s and 90 after 16 s. The narrower comparison can test delaying the first refresh by four seconds. It cannot test the full 16 to 24 s band. Under a 28.2 s limit, 12 s may permit two refreshes while 16 s permits at most one.

## Does a lost Timer3 service explain the V7 rescue pattern?

The first V7 run has 263 Timer3 observations with 144 distinct counts. The later run has 121 observations with 71 distinct counts. Both advance from 2 to 1,080 over about 539 seconds. The final minute is outside this comparison. The count spans launches and records firmware service. It cannot measure foreground turns or idle time.

As a sensitivity check, assume the published count is current at some instant during each read and follows a constant period P. For read interval [a,b] with count n, the origin must lie in (a - (n+1)P, b - nP]. Intersect these intervals over all reads within each run. At 500 ms both intersections are nonempty. Their widths are 21.993 ms and 1.270 ms. This includes two and four same-generation transitions into a rescued marker respectively.

To test one permanent loss, add one to every count after each candidate split and repeat the intersection. At exactly 500 ms none of 382 splits fits. Allowing a different constant period for each run leaves one feasible split in the first run between counts 293 and 840. The 273.793 s gap admits a period of approximately 499.225 to 499.400 ms. Persistent markers, jitter, changing periods and compensating events fall outside this model. The data give little reason to prioritize a single permanent loss over measuring replacement and rescue timing directly.

## Proposed comparison

Compare 12 s and 16 s by changing only same-work refresh at the existing baseline. Keep current-job revocation, new notifications, proof matching, retry cadence, recovery, protection and the 60 s / 20 RUN limits identical. Alternate the two settings in matched blocks. Report actual intervals that reached a refresh opportunity, including which ones were cut short by replacement, rescue limit or stop. A short window without a refresh opportunity cannot distinguish these policies.

Score accepted difficulty over full elapsed time including outages. As diagnostics record first RUN, first extraction, prior-work matches, retries, unsent clears and rescue ordinals by generation. Compare extraction per active generation-second separately from acceptance per elapsed minute. If refresh exposure moves but extractions do not, examine eligibility and delivery before attributing a rate change to ASIC work. If the rescue distribution shifts with refresh, separate watchdog resets in a later one-variable test. Do not infer idle time from a progress register.

### Interpreting short comparisons

The short trials can establish functional behavior. Their count variation makes them weak tests of a modest improvement. For planning a separate sustained experiment, assume equal exposure, independent stationary Poisson arrivals and unit difficulty at a reference rate of 2.0717 per minute. For each total count, use the smallest candidate count whose upper binomial tail under parity is at most 0.025. Average the passing probability under the alternative over the Poisson total.

| True increase | 60 min per setting | 120 min | 240 min |
|---|---:|---:|---:|
| 20% | 30.31% | 54.98% | 84.60% |
| 50% | 93.66% | 99.87% | >99.99% |

These are chances of detecting a gain above parity. To support a lower confidence limit above +20%, change the null candidate share from 1/2 to 1.2/2.2. If the true gain is +50%, the corresponding chance at 60 min per setting falls to 46.90%.

Prespecify the elapsed blocks. Retain complete zero-credit trials and include setup, outages and recovery. Missing receipts leave the rate unresolved. Varying difficulty, correlation within blocks or selecting the best of many settings requires separate analysis. No comparison above estimates actual performance or energy efficiency.
