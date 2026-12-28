# Can a host tell whether the enable byte was freshly read?

**Offline original-instruction replay.** No device was connected. The three example bytes below are synthetic. None is a measured board setting.

On the 2100 profile identified in [the mailbox comparison](g22-mailbox-destinations.md), the read at file offset 0xf218 returns a transfer result. The caller publishes two data words at 0xf250 and 0xf284, saves the result locally at 0xf288 and clears the command at 0xf368. The saved result is outside the published words. A single-byte request updates at most one of eight scratch bytes.

## Paired replay

Enter the periodic routine at analysis PC 0x1ed88 with only the mailbox due. Start the host data words at zero. For each candidate byte X compare three cases.

1. Retain scratch X,04 followed by six zero bytes. Model a negative address acknowledgment.
2. Use the same prior scratch and model acknowledgments and a read of X.
3. Start with 24,04 followed by six zero bytes, then model a successful read of X. This tests replacement rather than simply retaining the old byte.

Values in this table are hexadecimal. The first word is shown in numeric host register order.

| X | Possible source under FN8748 | Local result in cases 1, 2, 3 | DATA0 in all three | DATA1 and command |
|---|---|---|---|---|
| 16 | Pin | 0, 1, 1 | 16040000 | Both zero |
| 1A | Command | 0, 1, 1 | 1A040000 | Both zero |
| 1E | Command and pin | 0, 1, 1 | 1E040000 | Both zero |

The emulator supplied data at the bit sampling instruction at analysis PC 0x1dfe2. The firmware executed its own bus routine and publication code. Delays and diagnostic printing were modeled. A second reviewer reproduced all nine cases. This does not measure hardware timing, the likelihood of stale bytes, or the actual enable mode.

A decoder cannot recover the transfer result from the final mailbox contents alone. Repeating a plausible value is insufficient. A useful acquisition must bind the actual transaction result, exact returned length and data to the request, including clock and acknowledgment evidence. The first decisive field is global ON_OFF_CONFIG, which requires no page change. No output command is justified by this replay.

[Renesas FN8748 pp. 24–26](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=24) identifies the individual register and its interpretation. The [PowerNavigator digital multiphase guide p. 9](https://www.renesas.com/en/document/mat/powernavigator-user-guide-digital-multiphase#page=9) distinguishes offline project files from device telemetry. Do not assume the original stored project can be reconstructed by connecting a configuration tool.
