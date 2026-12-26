# First controller response on the cooling-only SD boot

On December 26, 2026, the controller interface returned four bytes at the application checksum address before any project-initiated MCU reset or image transfer on this boot. The returned word was `1b064af8` in the host protocol's byte order.

The operator made one four-byte pointer write for `0x4f000200` followed by one four-byte read. This changed the address pointer. No payload write, initialization, retry, or regulator request occurred. The kernel recorded adapter 0 totals of 0 before selection, 0 after selection, 1 after the pointer, 2 after the response and 2 after close. The two attempts had the same process identity. No recorded faults, commands or writer changes occurred. Both other adapter counters stayed at zero.

| Measurement | Observed |
|---|---:|
| Pointer call | 215.583 µs |
| Read call | 159.250 µs |
| Sequence including intervening checks | 794.083 µs |
| Mean wall power before, 21 readings | 14.705 W |
| Mean wall power after, 21 readings | 14.700 W |

The two wall-meter windows did not cover the transfer itself. The SD boot, fixed cooling and advancing four-channel fan feedback were verified at both boundaries.

The word differs from stock Mini G2.54 (`6028d0e0`) and the 2100 MHz derivative (`ffbefa6b`). A local screen of 124 binary files of the original packed length yielded 94 distinct code spans. Neither the received word nor the byte-reversed value matched their application code checksums. The screen used packed offsets [0xd000, 0x14e10), 8,068 little-endian words, most significant bit first within each word, seed 0xffffffff, polynomial 0x04c11db7 and no final XOR. Both known controls matched. Other layouts and unavailable images were outside the search.

A responding interface can return retained or uninitialized data. The value does not identify firmware, establish execution or date the last reset. The result establishes a working host transaction in this boot state. It gives no evidence of ASIC rail state or mining performance.
