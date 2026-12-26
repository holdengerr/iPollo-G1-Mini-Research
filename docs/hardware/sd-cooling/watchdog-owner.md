# Watchdog ownership on the cooling-only SD boot

On December 26, 2026, from 21:57:35.053 to 21:57:42.956 UTC, a metadata scan found one watchdog descriptor. PID 1 (procd) held the character device matching /dev/watchdog (10:130). No descriptor matched /dev/watchdog0 (248:0). Two device nodes do not imply two independent timers.

The observer compared character device numbers with 109 process descriptor targets using metadata only. It checked the matching process birth tick (1) for continuity. It never opened the watchdog or requested a timeout change. Boot identity, fixed cooling and controller accounting matched at both boundaries. All four tach channels advanced, with estimates of 4,425 to 4,575 RPM. There was no wall measurement in this test.

## What this changes

Preserve the existing service owner. The Linux 6.12.71 SD build includes the Allwinner watchdog driver. CONFIG_WATCHDOG_SYSFS is disabled, so the generic state and timeout attributes are omitted. The sunxi_wdt driver stops the timer at probe and supports a system reset on expiry when armed. Its 16 second default does not identify the effective timeout.

An open descriptor establishes neither the heartbeat interval nor the response to a stalled G22. Linux could continue servicing the watchdog while the G22 is unresponsive. There is no evidence here that resetting Linux disables ASIC power or retains cooling. The [G22 clock requirement](restart-clock-order.md) remains separate.

## H3 idle controls

The policy0 governor, minimum and maximum scaling files and cpuidle current_driver were absent. The matching SD build enables CONFIG_CPU_FREQ but omits CONFIG_CPU_IDLE. Its four CPU device-tree nodes list only compatible, device_type and reg. None declares operating points. These observations provide no measured clock frequency, residency or component power. The [idle measurement](dwell.md) covers the whole appliance.

See [temperature source availability](thermal-availability.md) for the separate Linux sensor dependencies.
