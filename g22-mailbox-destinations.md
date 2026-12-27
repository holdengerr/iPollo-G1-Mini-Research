# Why the existing G22 telemetry mailbox cannot switch off the ISL68127

The Linux monitor can request regulator telemetry in the tuned application. The mailbox has distinct paths for reads and writes. Only the read path was changed to accept the requested device address.

## Evidence from archived applications

The reference was the 85,520-byte 2100 MHz, 1480/1060 profile with SHA-256 `6ac8f005878f84bc68f6e17f19d60e1f840aad8033802ae61cce67686505431d`. Offsets below are file offsets. All 77 distinct equal-size binaries in the three compared collections matched the reference from 0xf16c through 0xf383 inclusive apart from the eight-byte read-address selection at 0xf204.

| Collection | Selectable read destination | Fixed read destination |
|---|---:|---:|
| PC-generated profiles | 34 | 2 |
| Frequency and voltage trials | 6 | 31 |
| Historical telemetry probes | 0 | 6 |
| Unique across all collections | 39 | 38 |

Counts are deduplicated by whole-file SHA-256 within each row. Do not sum overlapping collections. These are archived builds, not 77 physical experiments.

At 0xf204 the reference extracts the high byte into the address argument for the read at 0xf218. The fixed variant uses wire byte A0. At 0xf344 **both variants load A0 unconditionally** before the write call at 0xf350. The returned result is stored locally at 0xf354 and the mailbox command clears at 0xf368. The write therefore targets seven-bit address 0x50, whereas the recovered ISL68127 setup path uses 0x60 (wire byte C0). Sending a putative regulator command through this mailbox risks addressing a different peripheral. Do not test it by writing.

The distinction matters even for discovery. The legacy read path publishes scratch bytes without a separate downstream success indication. A cleared request alone cannot distinguish an acknowledged one-byte configuration result from an older byte. A separate diagnostic dispatcher accepts variable destinations. The diagnostic connection on the research unit was confirmed by its owner to carry G22 TX toward Linux RX only. It provides no return conductor for diagnostic commands.

## Implication for shutdown

The recovered initialization code already talks directly to the regulator on the G22 side. The next deciding measurement is an attributable read of the global enable-source configuration by a qualified bus owner. It needs no PAGE selection. [Renesas FN8748, pages 24–26](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=24) distinguishes always enabled, pin only, command only and combined control. The first two exclude an OPERATION-only shutdown in the installed mode. The other two justify studying command control but do not establish safe sequencing or actual rail decay.

The existing Linux monitor, a reset indication, a lower wall reading and a command acknowledgment each fall short of verifying both outputs. No bus transaction, controller modification or rail shutdown was performed for this comparison.
