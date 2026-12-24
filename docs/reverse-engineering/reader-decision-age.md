# Reader temperature and fan decision freshness on December 23

At 18:09 UTC the attempted 31-sample observation ended at its first health check. The installed Lua reader reported 57.81 °C and requested 50% fan duty. The four tach readings were 2650, 2675, 2625 and 2575 RPM. The core reading was 1060 mV at 2100 MHz DDR. One mining UART owner was observed.

| Field | Age at the on-device check |
|---|---:|
| Tach publication | 3 s |
| Mining statistics | 4 s |
| UART temperature | 7 s |
| Rail publication | 24 s |
| Fan decision | 34 s |

The decision age exceeded the 29 s admission limit. At the point of statistics publication it was already 30 s old. No cadence rows were collected. This establishes neither a stopped fan nor the duration or cause of the gap.

The installed 907462c service defaults to a 20 s control interval. The Lua status decoder can replace the displayed control temperature without updating the decision timestamp. No new PWM write is required for every decision. Temperature freshness, decision freshness, actuation and observed rotation require separate evidence. See [the earlier investigation](installed-reader-timing.md).

In the [earlier M36 observation](installed-reader-m36.md), including the decision timestamp reduces the estimated remaining freshness margin from 3.90 s for the tach alone to 2.90 s for the decision. Calculation uses 30 s minus 23 s decision age, 1 s timestamp quantization, 3.09 s observation bracket and 0.01 s uptime resolution. This assumes stable clock offset and describes cached evidence only. Neither observation measures a safe time to interrupt the reader.

No reader change, performance comparison or energy measurement occurred.
