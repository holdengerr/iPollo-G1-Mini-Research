# Duplicate response across address regions on the cooling-only SD boot

On December 26, 2026, a single request for the original relay frame header at 0x3f30 returned b33ec6c6. This exactly duplicates the last prior response at 0x4f00020c, obtained in a separate process several minutes earlier. The expected ff 55 sync bytes are absent in either byte order. **The RAM contents remain unknown.** A successful transfer does not establish that the bridge refreshed its data for the requested address. Retained output, address aliasing and equal contents remain possible.

The pointer write took 248.500 microseconds and the four-byte response took 163.250 microseconds. The sequence including intermediate checks took 846.917 microseconds. Adapter zero recorded eight attempts before selection, nine after the pointer and ten after the response and close. Both other adapters stayed at zero. No recorded fault or extra command occurred.

Fixed cooling remained in place. Four advancing fan channels gave estimates of 4450 to 4700 RPM. Each of two bracketing 21-sample wall meter windows read 14.7 W throughout. Neither window measured the exchange itself. No payload write, reset, firmware load or mining occurred in this test.

Before interpreting further RAM reads, check the original bridge addressing and read completion protocol against historical known-content transfers. Do not infer execution, rail state or standby qualification from these bytes.
