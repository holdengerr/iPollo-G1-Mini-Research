# What the hybrid boots establish about Timer0

The archived V7 and V8 application packages retain the 2100 MHz reference bytes at loaded ranges [0x103c4, 0x1080e) and [0x114f4, 0x11934). These cover the original timer setup and interrupt service, wait routine and relevant supply setup path. Both V7 run manifests identify the checked V7 application. The V8 association rests on the archived hour package and reports. These are package comparisons, not readback of executing memory.

The original service mask at 0x4f00002c was 15. The project restart path uses 1. Neither the later Timer3 markers nor pool acceptance on these hybrids qualifies the reduced mask. No matching physical receipt for that early custom path was found.

In the project startup sequence, the first mandatory two-tick wait on the normal successful path comes after several supply configuration writes. A failed timer could therefore be discovered after those writes. The revised experimental application requires two consecutive unit advances of the Timer0 software counter immediately after interrupt enable, before the first supply transaction. Repeated reads of the same value consume the finite polling allowance. A jump by more than one is rejected. The check uses unsigned subtraction, so the transition from the maximum word to zero counts as one.

The application still checks clock-provider availability before initializing any application peripheral. The current provider returns false. Consequently the new check is present in the linked image but unreachable with that provider. Its failure branch masks machine interrupts and returns to the parking loop. This does not disable already initialized peripherals or undo loader setup.

A local test with substituted counter values covered a stall, insufficient progress, two increments with a duplicate, a skipped count, a backward step and wrap. The poll budget bounds returning reads only. Counter progress does not establish the elapsed interval, the ISR source, continued liveness, or the absence of missed interrupts. No physical timer test or change in mining performance occurred.
