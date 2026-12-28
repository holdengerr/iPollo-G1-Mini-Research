# Fan feedback on the cooling-only SD boot

The existing helper counts rising edges over 1,000 loops. Multiplying by 25 produces its speed estimate, which alone cannot distinguish a slow scan from a fast fan. A passive ARM observer sampled its atomic file publications on the same boot. No fan command or MCU transaction was issued.

|Requested poll delay|Elapsed|Reads|Upper bounds on scan duration|Scans establishing at least 160 rises/s on all four channels|Observer CPU time|
|---|---:|---:|---:|---:|---:|
|250 ms|60.126 s|241|1253 to 1505 ms|0 of 55|68.377 ms|
|5 ms|30.002 s|5679|1074 to 1080 ms|27 of 27|1327.108 ms|

For three successive observed publications A, B and C, start the interval at the last read start of A and end at the first read completion of C. This covers the entire C scan under the single producer's sequential publication model. Round outward to milliseconds. Subtract one possible carried edge per channel, then divide by the interval. Repeated reads of C do not extend the first completion time. The faster trace uses the reader's internal millisecond brackets and the older trace uses outer call brackets.

Minimum lower bounds on the faster trace were 167.593, 163.114, 164.968 and 164.041 rises/s. The weakest channel cleared the proposed criterion by only 1.95%. The older trace lacked resolution to establish it. This comparison measures observability, not a change in fan speed. CPU cost rose from about 0.11% to 4.42% of one core. Each of two separate 21-sample wall power windows around the faster test read 14.7 W throughout. They cannot establish energy during polling.

The criterion translates the existing count threshold to elapsed seconds. It does not calibrate RPM, demonstrate adequate cooling under ASIC load or establish a manufacturer limit. Concurrent supervisor scheduling remains untested.
