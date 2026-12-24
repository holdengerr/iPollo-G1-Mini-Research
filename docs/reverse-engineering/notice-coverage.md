# Can successive job notices sustain a direct session?

**A 12 or 16 second seed refresh cannot solve the continuity problem by itself.** On the V8 hour timeline the longest stretch covered by overlapping 28.2 second notice windows was 108.86 seconds. The windows covered 95.75% of elapsed time in aggregate, split into 97 separate stretches. The existing bounded trial stops issuing work when it drains. It cannot combine these stretches into one continuous session.

| Archived host | Notices | Stretches | Longest s | Internal gaps | Median gap s | Total gap s | 58.2 s covered starts | 118.2 s covered starts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V7 initial | 27 | 17 | 59.02 | 16 | 1.725 | 25.26 | 1/24 | 0/21 |
| V7 later | 26 | 16 | 76.52 | 15 | 1.770 | 25.06 | 2/24 | 0/22 |
| V8 hour | 162 | 97 | 108.86 | 96 | 1.750 | 152.88 | 15/159 | 0/156 |

Start a window at each logged pool_job timestamp. Allow every notice to establish fresh work for 30 seconds less the existing 1.8 second drain reserve, even if it might be inadmissible. Merge strictly overlapping windows and clip at run end. For each duration count starts at notices with enough follow-up, then count how often the entire duration fits inside a single stretch. These overlapping starts are descriptive. They are not independent trial probabilities. The durations represent 60 and 120 seconds less the same reserve, assuming zero setup time.

Across all three records 89 of 127 gaps lasted at most 1.8 seconds. Even using the whole reserve would leave 38 gaps. Keep the reserve. The V8 maximum uncovered interval was 2.34 seconds. The buffered hybrid event times do not establish pool wire timing, direct host eligibility, ASIC idle time or the ability to earn additional credits.

## Decision for the native host

Measure whether the pool can supply a **distinct** template before the drain boundary. The native scheduler requests a template at login and the existing seed refresh preserves expiry. Its session-wide notification flag suppresses a template reply after any pushed job. A subsequent request needs separate correlation and protection against a newer job overtaking the reply. Preserve the existing repeated-header guard, stale-work rejection, pending submissions and bounded stop. If only identical templates are available, measure the cost of stopping and resuming on genuinely new work. Do not keep mining expired assignments.

See [the hybrid runs](sustained-custom-rescue-results.md) for the original host behavior and attribution limits.
