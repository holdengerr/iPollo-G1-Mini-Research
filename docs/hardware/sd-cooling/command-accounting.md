# What the controller command counter can establish

The project MCU increments its command counter when it recognizes a request. That happens before the regulator transaction. Both startup and active service publish the result words before clearing the command. A failed read can still advance the count and publish zero. The active path checks its voltage limits after clearing the command.

Consequently, a matching counter supports attribution of a request to the MCU. It cannot certify a new voltage measurement. Command retirement, matching the session, checking reply data and confirming that the regulator transaction itself succeeded remain distinct requirements.

## Active host check

The host checks three requests through startup. The revised restart path also checks each active rail reply. After the provider reports a matched idle reply with an allowed data word, the host reads the command count, session and count again. Both counts must equal four plus the number of previously accepted active replies. The session tag has its top bit set, while a valid count has that bit clear. A repeat of the immediate predecessor across either boundary fails comparison. The host stops on mismatch or exhaustion. It never advances thermal freshness with these observations.

The new reads share the original 270 ms reservation with the minimum 250 ms settling interval and provider work. They have at most 10 ms together, shortened by any earlier active reservation, acknowledgment or continuity deadline. The latest allowed request start does not govern a reply already in progress.

This check does not exclude independently cached register values or prove electrical behavior. The additional physical latency and the live provider's ability to prove retirement are unmeasured. No regulator or device transactions were performed for this change.
