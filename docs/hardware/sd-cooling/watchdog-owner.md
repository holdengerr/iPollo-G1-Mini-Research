# Watchdog ownership on the cooling-only SD boot

On December 26, 2026, from 21:57:35.053 to 21:57:42.956 UTC, a metadata scan found one watchdog descriptor. PID 1 (procd) held the character device matching /dev/watchdog (10:130). No descriptor matched /dev/watchdog0 (248:0). Two device nodes do not imply two independent timers.

The observer compared character device numbers with 109 process descriptor targets using metadata only. It checked the matching process birth tick (1) for continuity. It never opened the watchdog or requested a timeout change. Boot identity, fixed cooling and controller accounting matched at both boundaries. All four tach channels advanced, with estimates of 4,425 to 4,575 RPM. There was no wall measurement in this test.

## What this changes

Preserve the existing service owner. The Linux 6.12.71 SD build includes the Allwinner watchdog driver. CONFIG_WATCHDOG_SYSFS is disabled, so the generic state and timeout attributes are omitted. The sunxi_wdt driver stops the timer at probe and supports a system reset on expiry when armed. Its 16 second default does not identify the effective timeout.

An open descriptor establishes neither the heartbeat interval nor the response to a stalled G22. Linux could continue servicing the watchdog while the G22 is unresponsive. There is no evidence here that resetting Linux disables ASIC power or retains cooling. The [G22 clock requirement](restart-clock-order.md) remains separate.

## H3 idle controls

The policy0 governor, minimum and maximum scaling files and cpuidle current_driver were absent. The matching SD build enables CONFIG_CPU_FREQ but omits CONFIG_CPU_IDLE. Its four CPU device-tree nodes list only compatible, device_type and reg. None declares operating points. These observations provide no measured clock frequency, residency or component power. The [idle measurement](dwell.md) covers the whole appliance.

See [temperature source availability](thermal-availability.md) for the separate Linux sensor dependencies.

## SD v4 service interval and timeout mismatch

Static inspection of the retained ARM procd (SHA256 9e0e4c1d6101397baed8a228fde4794e52323c3c721b6b15d70c073d22d3e4e8) found a five-second initial feed interval at 0x14024 and a 30-second initial timeout at 0x14028. The startup call at 0x70b4 reaches WDIOC_SETTIMEOUT at 0x10b58 with the latter address. On the matching Linux 6.12.71 build, sunxi_wdt.c sets max_timeout to 16 seconds and supplies no max_hw_heartbeat_ms. The generic watchdog_timeout_invalid check and watchdog_dev.c reject an unchanged 30-second request with EINVAL. This is a conditional code-path finding. Neither the live argument nor the resulting hardware timeout was captured.

The callback writes one X at 0x700c and schedules the next call at 0x7044 even after logging a negative return. The descriptor at 0x14004 is shared with the timeout routine. A scheduled callback cannot prove successful service. Even a successful feed every five seconds would leave four seconds per interval outside the supervisor's one-second freshness window. Preserve PID 1 ownership. A Linux watchdog feed cannot establish G22 progress or selective compute shutdown.

## Earlier init and handover

The retained v4 init (SHA256 83c95d1b09d464a7975cbf500fd02f0f815c428da23f53f11b50e5ae3268a478) also requests 30 seconds. The ioctl at 0x169c takes the word at VA 0x4018 (file offset 0x3018). On the descriptor handover path init formats its descriptor, sets WDTFD at 0x1f94 and executes /sbin/procd at 0x2004. The receiving routine at 0x4708 in procd parses the descriptor, stores it at 0x14004 and clears WDTFD. The subsequent timeout request uses the separate procd word at 0x14028. Handover supplies no successful-feed timestamp.

The embedded g1.dtb lacks timeout-sec. The image region before SquashFS lacks a literal sunxi_wdt.timeout or hyphenated equivalent. None of 39 files under /etc/init.d and /lib/preinit plus /etc/preinit contained watchdog or WDTFD text (case insensitive). This limited search cannot exclude runtime overrides or indirect calls. The driver initializes timeout to 16 seconds before watchdog_init_timeout. With no override and both 30-second requests rejected, 16 seconds is the expected configured default. No actual reset interval or successful service was measured. Do not use this estimate for a protection deadline.
