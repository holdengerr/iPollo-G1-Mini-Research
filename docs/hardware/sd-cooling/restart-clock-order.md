# G22 restart application and the clock check

This is an offline RV32I link comparison. Both builds have an unavailable timebase. Neither build was run on the miner.

## Prior restart application

The 27,368-byte application (SHA256 cd0ace15bab854c6c7793e7ba344816d929a830401c094ea9d0c1d55a4834176) could reach UART setup, Timer0 interrupts, rail programming, clock setup and ADC calibration before testing the foreground time source. The pre-A4 sensor generations and mailbox handling also precede that test. With a valid A4 exchange, the success path resets ASIC gates, initializes banks and configures the operating mode. The foreground publishes an initialization marker before first_rail calls tc_now. Here tc_read always returns false. The stop path requests clock gating. There is no electrical confirmation from that request.

A previous description of early rejection applied to a different guarded build. The restart application could wait for A4 without reaching the clock check.

## Early guard revision

The 27,388-byte application (SHA256 7251949716ef018dcc4823108a6c029f1d0173b3b0124ea61a127c97cdb612f9) uses the existing early capability predicate in the private build copy. On valid entry the linked call at 0x1023c reaches 0x135cc, returns false and branches at 0x10240 to 0x1041c. After restoring the stack and registers it parks at 0x100a4. This excludes application peripheral initialization along that path. The loader has already performed controller setup. Trap and invalid-token paths are separate. No real clock reading, sensor generation or mining job can be inferred from the guarded build.

## What a session word proves

Both applications store the session at 0x4300 at PC 0x10054, fence, check readback and branch to boot_entry on success. The earlier loader publishes the same tag at 0x4304, and the application data contains it at 0x3000. The runtime later reuses the region in builds that reach engine initialization. A read of 0x4300 immediately following 0x4304 could repeat the preceding response. A match alone cannot establish application execution, a completed readback, progression or elapsed time. The two advancing sensor generations required by the host are supplied by a fixture in offline restart tests. The unbound guarded application cannot produce them.

## Which interrupt vector was checked?

Later offline restart links share the following sequence. The baseline is 27,556 bytes (SHA256 9269ddd2908887b7a44eaf9e0b6b0a23cf2f9dd9a9ad36077cb52a16a7396017). The ADC and staging candidate is 27,692 bytes (SHA256 59834188f3224bc05b6336fba8f02186c2117f033d593d6d4ef317d19cc8a3de). Neither was run on the board.

| Loaded PC | What the linked instructions establish |
| --- | --- |
| 0x1000c and 0x10010 | Write and read back the parking vector at 0x10084. |
| 0x1009c | Replace it with the boot handler at 0x100a8. This write has no corresponding vector readback. |
| 0x102d8 | The unavailable provider causes both applications to return before initializing Timer0. |

The following paths are conditional on reaching timer setup in a future implementation. They are unreachable through the present successful entry path.

* At 0x1045c the code assigns 0x80 to mie. At 0x10460 it enables interrupts. The call at 0x10468 checks for two consecutive unit advances of the software counter.
* The handler at 0x10124 tests the sign of mcause and then bit zero of the pending register. It does not validate or record the full cause number. After acknowledgement it increments the word at 0x3de4. Both rejection paths share one trap marker.
* No progress and a skipped count return through the same failure path. Success continues to supply setup. Neither outcome publishes a dedicated result before supply setup.

The existing session word cannot distinguish those outcomes. An early measurement needs a fresh session, readback of the active vector and interrupt mask, the observed cause and pending state, initial and final counts and a distinct reason for termination. Both success and failure must end before supply setup for a timer-only experiment. A stationary software count cannot distinguish timer failure from failed interrupt delivery. Advancing counts alone cannot calibrate milliseconds or establish continued service after the foreground masks interrupts.
