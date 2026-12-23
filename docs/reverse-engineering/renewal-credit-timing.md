# Accepted work near the proposed renewal request

Keep the 25-second request as a one-shot compatibility experiment. A quiet submit queue at the moment of request does not protect the value of work still underway. Count original-assignment credits and replacements separately before enabling repeated requests.

Across 212 complete intervals between hybrid host job records, 134 extended past 25 seconds. At the 25-second mark none of those 134 had an observed submission awaiting its reply. Only one had another job record in the next 800 ms. Seven credits came from submissions after that mark and before the next job record. All seven had a host ACK enqueue after 25 seconds. No first-byte timestamp is available.

| Run | Host ACK enqueue s | Submit s | Positive reply s | Next job s |
|---|---:|---:|---:|---:|
| V7 initial | 26.20 | 26.35 | 26.52 | 29.88 |
| V7 later | 27.48 | 27.57 | 27.69 | 29.98 |
| V8 hour | 29.46 | 29.73 | 29.85 | 29.96 |
| V8 hour | 25.47 | 25.74 | 25.86 | 30.06 |
| V8 hour | 28.88 | 29.15 | 29.38 | 30.05 |
| V8 hour | 27.78 | 28.04 | 28.16 | 29.98 |
| V8 hour | 28.92 | 29.18 | 29.41 | 29.96 |

Measure age from the logged pool job used for dispatch. Join results by work and proof digests, generation, submission ID and timestamp. Four of these submissions preceded the direct worker's 28.2-second drain boundary. The other three already fall in its drain interval. Neither group estimates how many credits a direct replacement would lose or gain.

All 54 archived positive submission responses took 120–500 ms from recorded submission. This is a different operation from requesting a template. The hybrid log combines pushes and initial templates. The records cannot establish whether a second template request on the same connection returns a fresh header within 800 ms.

For the direct experiment preserve the clean-job cutoff immediately. Separate explicit non-clean retention from clean or unknown replacement semantics, identify older results delivered after replacement, and compare total difficulty per elapsed minute with the no-request control. See [notice coverage](notice-coverage.md) for the interval calculation.
