# Startup receipt expiry during a pending status request

An accepted loader receipt does not authorize ASIC work. The experimental host checks a session identifier, four checksums and the same identifier again. It then requires two advancing phase-one sensor generations in the current session with no commands observed. A static first generation cannot meet this requirement.

The restart application with the unavailable clock parks before publishing sensor data. To exercise a stronger stale-data case, a redirected host test supplied a valid loader receipt and one plausible sensor generation twice. The two acquisitions contained 14 words each. After 34 total word reads the loader comparison was complete, the worker had not started and the sensor evidence was insufficient.

The test queued a status request and polled it exactly at the exclusive 400 ms receipt deadline while overall power supervision remained valid. Before the correction the control path could yield without testing the shorter deadline. The original build failed the required immediate fault assertion. There was no observed work admission.

The corrected host checks the stage deadline before yielding to pending control traffic. A stop request still takes precedence. At expiry the test requires an emergency trip, a faulted owner, no further receipt or sensor reads and no worker start. The 400 ms budget belongs to this test. It is not a measured MCU startup latency or a new physical timing requirement. The separate one-second sensor age limit is enforced on acquisition.
