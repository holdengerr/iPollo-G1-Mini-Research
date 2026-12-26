# What a G22 mailbox print proves

## Retained physical observations

The November 29 B and restore diagnostic tails contain the following complete eight-digit request fields after the literal EEPROM COMMAND prefix. Both tails end before the respective service stop. These are two saved captures, with no new bus access.

| Requested device byte and register | B | Restore |
|---|---:|---:|
| C0 8B voltage | 100 | 96 |
| C0 8C current | 103 | 94 |
| C0 96 output power | 98 | 93 |
| C0 88 input voltage | 98 | 93 |
| C0 97 input power | 96 | 94 |
| 62 21 DDR target | 99 | 95 |
| 60 21 core fallback target | 0 | 0 |
| Complete runs of the first six prints in order | 83 | 85 |
| Unexpected transitions between recognized ordinary prints | 32 | 19 |
| Malformed or incomplete fields after an intact prefix | 1 | 0 |

Count uppercase hex followed by a space. All recognized requests here specify operation 1 and length 2. Start a run at C0018B02. Compare adjacent ordinary codes cyclically. Reset adjacency on a fallback, unknown or malformed field. Missing prefixes and intervening non-command output are invisible. These are counts in filtered text. They cannot quantify bus failures, missing transactions, elapsed intervals or successful cycles.

## Running miner on December 26

A single read-only observation at uptime 262424.89 through 262424.91 seconds checked the initial 262144 bytes of the existing diagnostic file. File identity and size matched at the boundaries. The observer opened no serial interface and issued no regulator commands. Only aggregate counts were retained.

All 913 exact prefixes had recognized fields. In table order the first six counts were 158, 154, 154, 145, 147 and 155. There were zero observed core fallback prints, 124 complete six-print runs and 62 unexpected ordinary transitions. The read duration measures file observation only. It gives no duration for the underlying requests. The retained prints cannot exclude fallback outside the file or in missing output.

Only 158 of the 913 prints show the command handled by the project-owned core-only path. A direct swap with the legacy monitor still issuing all six requests would leave 755 observed request instances outside that interface. This is a compatibility count, with no inference about time lost or request success.

Aggregate receipt SHA256 2bdd284e5fa95e9aa55ef259d9e755ae1298c52cc36ba209c85ef84a6d3f56ef.

## Why a fresh command can return old data

In the G-2.54 reference (SHA256 4c8a4e27dae159fbb9785dc711ec4f823d4b74d68a43844e39fc6bce5032d3b1), the format string at RAM 0x33ed (file 0x3ed) is used before dispatch. The stock read path forces device byte A0. The tuned variant 6ac8f005 uses the upper request byte. The print alone therefore cannot identify the physical destination or loaded variant.

Both paths call the reader at analysis PC 0x1f218 (file 0xf218, loaded 0x12218). Its address, command or repeated-start address checks can return failure before the first destination store at 0x1db3e. The caller publishes both scratch words at 0x1f250 and 0x1f284 without conditioning publication on the return value, then clears the command at 0x1f368. Clearing host-visible data before issue does not clear this separate MCU scratch buffer.

For example, if a retained voltage word is 1060 and the next current request fails before replacing it, the reference host accepts 1060 as raw current and displays 106.0 A. An offline QEMU replay of both pinned images entered at 0x1ed88 with that prior word at entry SP minus 0x28, zeroed host data and a C0018C02 request. Holding the synthetic bus input at the negative acknowledgment level left scratch bytes 24 04 and produced DATA0 0x24040000, DATA1 zero and COMMAND zero in both binaries. The acknowledged all-low control replaced both bytes with zeros. The regulator routine ran directly, with no scripted return. Print and delay helpers were modeled, so timing is outside the scope of this replay. This establishes behavior under injected conditions. Neither capture includes paired ACK and returned-byte evidence to determine whether it happened. Equal consecutive words across different fields are insufficient to diagnose it.

## Implication for custom firmware

The existing project-owned initialization and active core-only paths already select zero on a failed read. This prevents the demonstrated reuse in that code. The shared zero still cannot distinguish a valid zero from failure. These implementations cover the core voltage request only. The six-command legacy sequence cannot be transferred to them unchanged.

For a wider project-owned path, capture a request identifier and per-operation transport result at the producer, invalidate the reply on failure and bind the returned length and bytes to that same request. A diagnostic print, command clearance or advancing cache timestamp alone cannot supply this evidence.

Diagnostic member SHA256 in table order

- bd2d1df1d1e88a15a1a330cf1595685ca8f05361af38d8ad02eadb762b662794
- 73cf8b276a38571d558aa19bd393049246468bdf1e32d7af13d8d805eed54f06
