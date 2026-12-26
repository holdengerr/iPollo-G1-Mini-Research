# G22 restart application and the clock check

This is an offline RV32I link comparison. Both builds have an unavailable timebase. Neither build was run on the miner.

## Prior restart application

The 27,368-byte application (SHA256 cd0ace15bab854c6c7793e7ba344816d929a830401c094ea9d0c1d55a4834176) could reach UART setup, Timer0 interrupts, rail programming, clock setup and ADC calibration before testing the foreground time source. The pre-A4 sensor generations and mailbox handling also precede that test. With a valid A4 exchange, the success path resets ASIC gates, initializes banks and configures the operating mode. The foreground publishes an initialization marker before first_rail calls tc_now. Here tc_read always returns false. The stop path requests clock gating. There is no electrical confirmation from that request.

A previous description of early rejection applied to a different guarded build. The restart application could wait for A4 without reaching the clock check.

## Current restart application

The 27,388-byte application (SHA256 7251949716ef018dcc4823108a6c029f1d0173b3b0124ea61a127c97cdb612f9) uses the existing early capability predicate in the private build copy. On valid entry the linked call at 0x1023c reaches 0x135cc, returns false and branches at 0x10240 to 0x1041c. After restoring the stack and registers it parks at 0x100a4. This excludes application peripheral initialization along that path. The loader has already performed controller setup. Trap and invalid-token paths are separate. No real clock reading, sensor generation or mining job can be inferred from the guarded build.

## What a session word proves

Both applications store the session at 0x4300 at PC 0x10054, fence, check readback and branch to boot_entry on success. The earlier loader publishes the same tag at 0x4304, and the application data contains it at 0x3000. The runtime later reuses the region in builds that reach engine initialization. A read of 0x4300 immediately following 0x4304 could repeat the preceding response. A match alone cannot establish application execution, a completed readback, progression or elapsed time. The two advancing sensor generations required by the host are supplied by a fixture in offline restart tests. The unbound guarded application cannot produce them.
