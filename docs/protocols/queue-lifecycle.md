# When identical host traffic hides a queued result

Two synthetic instruction-replay pairs produced the same sequence of host messages and MCU output bytes within each pair. A second result was absent in one run and copied into a queue slot in the other. Only the internal state distinguished the outcomes. This establishes an observability limit for the original MCU. Physical frequency, valid proof origin and accepted work lost remain unknown.

## Two orderings

| Input order | With no second result | With B already queued behind A |
| --- | --- | --- |
| A sent, positive reply, transmit poll, valid replacement | A retired | A retired. B inherited the remaining retry countdown. Replacement cleared B before its first send. |
| A sent twice, one positive reply for each copy in separate polls | A retired, second reply had no successor | The first reply retired A. The second advanced the consumer over B before its first send. |

The fixture starts a fresh send at timer 1 and reloads 751 after a completed send. Physical tick duration is unknown. A replacement handled before the next transmit poll can clear a result even at timer 1. Neither the result tag nor the queue slot appears in the ordinary [positive reply](ack-nack-behavior.md).

## Accounting across the fixtures

The internal replay supplied 723 probe records and 187 action boundaries. The common trace covered both original and fixed 2100 MHz instruction fixtures. Fifteen scripts began with an empty queue. Their 27 generation rows contained 35 READY reads, 24 copy-and-clear paths, 24 committed slots, 18 first completed sends and four retries. Seventeen slots retired by reply after a send, two by reply before a send, one by replacement after a send and four by replacement before a send. Peak depth was two. These selected cases measure test coverage. Computing a physical loss percentage from them would be misleading.

A separate capacity test began with 63 seeded slots of unknown origin. At full occupancy a copy could overwrite the oldest slot before the capacity check, without a new commit. A commit-only observer misses that case. A READY latch retained across launch also leaves production generation unresolved. Host queue depth measures a different buffer.

## Reproduce the reduced comparison

Run **python3 -B paired_queue.py** from this directory with Python 3.9 or newer. The [standalone model](paired_queue.py) supplies both orderings with and without B. It checks scheduling logic only. The wider instruction-replay totals above require separately archived fixtures.

The tuples show sent tags, unsent retirements by reply, unsent clears and replies applied to the wrong already-sent slot. Only the synthetic oracle knows which result a reply concerns. The scheduler never uses that label.

* Arming the next slot immediately lets B send before replacement in the first ordering. In the repeated-A ordering it lets the second reply for A retire an already-sent B.
* Refusing to retire an unsent slot and retaining the countdown after a retry moves the second loss to replacement. A sufficiently late reply for A can still retire a sent B.
* Replacement before the next poll always wins. No policy here resubmits cleared work, delays clean replacement or sends extra acknowledgments.

The next physical discriminator is a generation and slot ledger covering copy, commitment, completed transmission, retries, actual consumer advancement and replacement. Censor missed records and unresolved concurrent updates. Correlate only independently validated results with pool replies. A quiet progress register cannot establish idle time.
