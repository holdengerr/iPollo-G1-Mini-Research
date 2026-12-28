# Five-second UART status prediction and a separate 92-second gap

One G1 Mini with the original MCU and Lua reader 5908f063, December 27, 2026 UTC. The observer read the existing statistics and tachometer publications. It never opened the UART or changed the operating point.

## Prospective quiet window

Before collection we fixed a five-second grid from the last valid status timestamp in the opening snapshot. Score only whole-second timestamps strictly after the opening observation and strictly before the final statistics publication. Use host event timestamps. They have one-second resolution and include any receive and processing delay.

Seven health snapshots spanned 60 target seconds. The anchor was 1786993515, the opening observation 1786993517 and the final publication 1786993575 on the target clock. All **11 of 11** predicted timestamps from 1786993520 through 1786993570 appeared. A twelfth status at the closing boundary was excluded. The result count stayed at 189, resynchronizations at 264 and pool counters at 112 accepted and two rejected. This interval provides a quiet reference with no test of competing result traffic.

At the snapshots, temperature ages were 2–3 seconds, control ages 7–18 seconds, automatic fan demand 50% and tach indications 2500–2625. The rail cache published three distinct epochs with 1060 mV reported throughout. No physical temperature calibration, measured rail decay or performance inference follows.

## Retrospective evidence before the window

The opening snapshot's rolling history contains consecutive parsed status timestamps 1786993382 and 1786993474, separated by 92 seconds. The prior observation and this opening observation were 170 target seconds apart, versus approximately 170.14 seconds of uptime. That agreement supports the coarse interval but does not establish clock stability at every instant. This gap was discovered after recovery. No live temperature reading during the gap is implied.

Between those two observations the reader added 14 status records, nine valid results, 11 resynchronizations and seven accepts. The status ring retained only the last 12 samples. All nine new result events and 11 new resynchronizations were accounted for by the separate rings. With seconds relative to the start of the 92-second gap, events strictly inside it were:

| Type | Seconds after the preceding status |
|---|---|
| Parsed results | 1, 19, 66, 88 |
| Resynchronizations | 18, 18, 65, 65, 88, 88, 89 |

The adjacent result at +19 and resynchronization at +65 were 46 timestamp seconds apart. There were no intervening recorded events in these two categories. The earlier five-slot alignment does not generalize to every missing status. A mechanism requiring a separately logged result or CRC failure at every missed slot is insufficient. A single longer stall, incomplete frames, unlogged bytes, scheduling changes and MCU silence remain possible. The records cannot identify which occurred.

## Cooling cross-check

Using the fourth through seventeenth publication boundaries from the earlier individual PWM1 increase gives 14.06–14.34 seconds. Across the 13 subsequent reports channel 1 recorded 2392 rising edges, or about 167–170 detected rises/s. The other three channels recorded 1294–1309 each. A previous collective full request also produced about 167–170 rises/s on channel 1. The single-channel trial failed its final sensor freshness check. These edge rates do not establish rotor RPM without pulse-count and capture calibration.

A matched comparison needs separate timestamps for acquisition, host receipt, parsing and publication. The quiet interval should not be counted as evidence of a correction. Thermal protection must work during missing status independently of fan RPM.
