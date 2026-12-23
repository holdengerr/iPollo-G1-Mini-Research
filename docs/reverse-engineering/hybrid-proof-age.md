# Separating proof age from the latest work dispatch

The [V7 runs](sustained-custom-rescue-results.md) and [V8 hour](one-hour-asic-work-result.md) give a reason to compare **12 and 24 seconds between same-work seed refreshes** after commissioning. Keep prompt replacement on new work and the existing eligibility rules. These historical runs used a different scheduler and cannot estimate the effect of making that change.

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

The interval most relevant to postponing refresh was 12 to under 24 seconds. V8 yielded 15 current matches and 14 positive replies over 819.48 seconds there. The remaining two later matches came in 169.93 seconds of exposure. Moving the refresh would also change the subsequent work timeline. None of these counts estimates how many credits refresh would save or cost.

Group whole generations by dispatch time in twelve consecutive five-minute cohorts. Draw twelve cohorts with replacement, using the same draw for both age groups. For each group divide total current matches by summed exposure. Divide the 12 to under 24 second rate by the early rate. In 50,000 draws using Python Random(71).choices, the middle 95% ranged from 0.77 to 3.47. Six ten-minute cohorts instead gave 1.12 to 3.21. This instability and the selection of surviving work prevent interpreting either range as a confidence interval for a policy effect.

## Proposed comparison

Compare 12 s and 24 s by changing only same-work refresh at the existing baseline. Keep current-job revocation, new notifications, proof matching, retry cadence, recovery, protection and the 60 s / 20 RUN limits identical. Alternate the two settings in matched blocks. Report actual intervals that reached a refresh opportunity, including which ones were cut short by replacement, rescue limit or stop. A short window without a refresh opportunity cannot distinguish these policies.

Score accepted difficulty over full elapsed time including outages. As diagnostics record first RUN, first extraction, prior-work matches, retries, unsent clears and rescue ordinals by generation. Compare extraction per active generation-second separately from acceptance per elapsed minute. If refresh exposure moves but extractions do not, examine eligibility and delivery before attributing a rate change to ASIC work. If the rescue distribution shifts with refresh, separate watchdog resets in a later one-variable test. Do not infer idle time from a progress register.
