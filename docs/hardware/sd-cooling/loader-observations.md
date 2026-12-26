# What changed at the G22 loader reporting address

A second review of the [December 4 loader comparison](../../firmware/loader-tail-comparator.md) matched each post-release observation to the earlier value of the same word, 0x4f000208. Each attempt recorded the same release write result (ENXIO) and native process exit (1).

| Attempt | Before intervention | Expected marker | Native read after request | Separate terminal read | Outer interval |
|---|---|---|---|---|---:|
| Compact loader | 5f3eb671 | 7394e265 | deadbeef | deadbeef | 4.873576 s |
| Stock-derived tail | 5f3eb671 | 72d18b64 | 72d18b64 | 72d18b64 | 5.236202 s |

Both words changed. Only the stock-derived tail published its expected marker. Its six modified-region readbacks also matched before the release request. Taken together, those observations support execution of the changed tail in that attempt. The compact result leaves execution unresolved.

The two readbacks per attempt used the same controller interface. Their agreement does not provide an independent electrical observation. The intervals include staging and the verification wait. Neither interval measures launch latency or the first instruction. Archive sections are grouped by file, so event order follows the recorded phases and monotonic observations.

These are historical captures. They do not establish that a later cooling-only SD boot ran either image.
