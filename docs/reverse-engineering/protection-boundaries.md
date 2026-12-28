# G1 Mini protection and recovery boundaries

> **Update, December 27.** Several gaps on this page have since been closed on one unit. Linux can hold both ASIC clocks and confirm it. The regulator settings have been read (`ON_OFF_CONFIG` is `0x16`). A guard service stopped an unsupervised ASIC by itself. See [stopping compute](../hardware/physical-standby.md). Still true: **nothing is known to stop the ASIC if Linux hangs.**

**Stopping the host service does not establish that the ASIC is off.** In two checks during a stopped interval, no process held the mining UART. The four fans reported 4,475–4,600 RPM and the advancing rail cache reported 1,060 mV core. ASIC activity, instantaneous temperature and wall power remained unknown. In a separate recovery, the original service restarted and accepts rose from 3 to 7 over 49.63 seconds. That demonstrates recovery on one boot.

## Which responses remain available?

These are source paths conditional on the named components still running. No fault was injected.

| Event | Available response | Limit |
|---|---|---|
| Lua exits | The [supervisor] waits for exit and relaunches with a 5–60 s backoff. | [Lua cleanup] can also request stock services on normal or caught-error exit. Check UART ownership again. Actual overlap is unproven. |
| Lua hangs or its supervisor dies | Separately running helpers or MCU code may continue. | No child health deadline in the supervisor. The fan loop depends on Lua. |
| High temperature or tach loss | [Automatic fan control] uses the highest valid board reading. Defaults request maximum at 70 °C. Missing or stale temperature branches use a 30 s threshold. | [UART status] can refresh before a valid temperature decode. [Fault reporting] flags heat and nonpositive tach readings under its configured checks. A recorded PWM request can survive helper failure. |
| Rail helper exits or stalls | The [service] launches it separately after a default 180 s. | No dedicated restart loop. [Boot health] can mark success on accepts before checking required telemetry. Missing telemetry only logs. |
| UART fails | The separately running rail service may retain access over a functioning bridge. The direct firmware has a one-second tagged query timeout after RUN, contingent on a working foreground and clocks. | Neither lost communication nor a stale rail cache indicates that ASIC load has fallen. |
| Service stops or host fails | The stop script signals processes. A running MCU may still execute local checks. | No demonstrated host-loss cutoff. Full service restart includes MCU initialization. |
| Regulator bridge stalls | UART status and host fan control may survive if the MCU remains responsive. | A blocked MCU transaction can prevent both monitoring and foreground shutdown. Rail values cannot establish a new measurement. |
| MCU stalls | Only protection independent of the failed component can be credited. | No verified independent trip or continued cooling in this failure state. |

## Original MCU control flow

The reconstructed Mini application sends sensor 0 in status and compares sensor 1 separately. At packed code `>= 0x1951` it writes `0x10001` to both clock controls, sets a hold and requests rebuild. Below `0x1650` it clears the hold. These are firmware codes. The control acknowledgement for `A6` precedes the same pair of writes.

The hold suppresses recovery after six unchanged progress comparisons and skips conditional rebuild. Work staging still runs, and valid work can issue START. The governor can reprogram both clocks and issue START even when the tuned scalar stays fixed at 175. The secondary scalar normally follows floor(primary × 1.8). Neither the write pair nor the progress counter measures physical shutdown or idle time.

## What the rail cache establishes

The archived installed ARM helper and its rebuild match SHA-256 `e487340bc5c9747c8f64f9cbcf49776c0ab0a0b3d204f9bf79502c26bed51063`. The [public reader] rejects words `0` and `0xffff` before range checks, including current and power. Zero cannot certify a de-energized rail. [Any one valid field][sample] sets `ok`. Invalid core voltage permits a doubled `0x60/0x21` fallback. DDR uses doubled `0x62/0x21`. These are device bytes and command values. Neither fallback establishes independently measured voltage.

The reader makes six sequential requests, seven with fallback, with nominal 250 ms waits and a final cache timestamp. It does not select a page or verify completion. Reconstructed mailbox reads use the requested address on the tuned image and fixed `0xa0` on the stock image. A failed regulator read can leave old scratch bytes available for publication. Physical incidence is unknown. The MCU also checks rails separately and can reprogram setpoints on low readback.

[Regulator input power][regulator] spans the controller, while output power is paged. A historical observation paired roughly 95 W at the wall with about 62 W across two reported outputs. In another run ten cache reads represented four publications spanning 95 s. Input codes ranged from 74 to 102. Neither series establishes synchronized wall energy per accepted difficulty.

## Remaining evidence

Board photographs identify an ISL68127 and EN0/EN1 labels. Enable routing, polarity, installed OPERATION and ON_OFF_CONFIG settings and fan supply independence remain unresolved. A defensible independent stop needs a verified path outside the failed controller, measured loss of ASIC load, cooling through rundown and a controlled restart. Firmware timeouts alone cannot cover a stalled foreground or stopped clock.

[supervisor]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/openwrt/bin/g1m-miner-supervisor#L15-L65
[UART status]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/custom-grin-miner.lua#L2861-L2884
[Lua cleanup]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/custom-grin-miner.lua#L1494-L1504
[Automatic fan control]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/custom-grin-miner.lua#L847-L901
[Fault reporting]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/custom-grin-miner.lua#L1290-L1317
[service]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/openwrt/init/custom-miner.init#L175-L292
[Boot health]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/openwrt/bin/v028-g1m-boot-health.sh#L9-L30
[public reader]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/native/g1-railmon.c#L59-L110
[sample]: https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/7a38a507d0cdbf0815fb72be8a27e814cfb98f22/src/miner/native/g1-railmon.c#L122-L204
[regulator]: https://www.renesas.com/en/document/dst/isl68127-datasheet#page=43
