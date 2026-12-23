# Installed G22 reader cadence and energy

On December 23, 2026 we measured the pre-beta Lua reader and existing G22 firmware without changing mining settings. The endpoint reported 2100 MHz DDR, 1060 mV core, 57.3 °C and four fans at 2500–2575 RPM. The 1480 mV DDR setting was not independently measured.

## Same-boot interval

Subtract cumulative reader counters across 4903 reader seconds. At reported difficulty one, 183 positive pool replies give 2.2394 accepted difficulty units per minute. Two submissions were rejected and the host suppressed two stale results. The conditional exact 95% Poisson interval of 1.9267–2.5885 includes the historical beta.1 rate of 2.0717. This was an unmatched observation without independent pool verification.

Two wall meter observations bracketed each endpoint. Comparing corresponding readings gives 139.102 Wh over approximately 4905 seconds, or 102.1 W and about 1316 positive replies/kWh. Inner and outer energy differences were 138.983 and 139.221 Wh. This range excludes meter calibration and reporting delay. Meter continuity is inferred from the configured mapping, model and advancing counters. The endpoints lack a comparable device identifier.

## What the host can distinguish

Of 245 decoded result frames, the reader classified 56 as duplicates. The host counted 267 result resynchronizations, including 12 silent drops. Their rate fell from 14.88/min in the preceding short observation to 3.27/min. Neither a lost proof count nor a wire error rate follows from these events.

The reader counted 705 status frames, one every 6.95 seconds on average. Applying the recovered countdown values gives (5000 × 705 + 50 × 245) / 4903 = 721.45 nominal decrements per second. Counting each resynchronization as another transmission would give 724.17. Both estimates depend on frame coverage and scheduling. Neither estimate bounds the timer rate. A separate count of serviced Timer0 interrupts over the same interval would help distinguish slow timer service from delays elsewhere in status delivery.
