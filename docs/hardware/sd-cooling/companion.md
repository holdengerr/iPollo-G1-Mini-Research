# Three complementary controller reads on the cooling-only SD boot

The same SD boot returned three more controller words on December 26, 2026. The first address was left untouched. All three new values differ from the G2.54 Mini comparison at the corresponding address.

| Address | Historical role | Response | G2.54 Mini | Sequence time |
|---|---|---|---|---:|
| 0x4f000204 | Application data | f5dc761d | 2ec733c1 | 825.750 µs |
| 0x4f000208 | Loader code | 2046a426 | 5f3eb671 | 778.542 µs |
| 0x4f00020c | Loader data | b33ec6c6 | fe5b9c7a | 701.791 µs |

Each time covers one pointer write, intervening checks and one response. Kernel accounting advanced from two to eight attempts on adapter zero, with one expected process change. The other two adapters stayed at zero. There were no recorded faults or commands. The reader performed no reset or payload write.

The two 21-sample meter windows averaged 14.7 W each. They bracketed the test and did not measure the transactions themselves. Fixed kernel cooling and advancing four-channel fan records passed at the boundaries.

## Interpretation

The loader-data reference fe5b9c7a is common to the archived V240 and G2.54 Mini and full-size comparisons. Even this shared value differs. The [earlier application code observation](controller-response.md) and these three words therefore provide no match to those known publications. They were acquired separately and cannot be treated as an atomic snapshot.

The original loader and application write different slots. Some custom builds reuse the loader-code slot for a status word. Successful reads establish a responding interface. They do not establish that the words are current checksums, that any particular firmware is executing or that power rails are off. Distinguishing retained data from autonomous execution requires a separate observation with known semantics.
