# Attended OpenWrt SD boot on a G1 Mini

The G1 Mini booted the experimental SD environment with fixed kernel cooling and no automatic mining. The owner reported inserting the card with power off and seeing all four fans turn after power returned. We did not observe the shutdown interval or early fan startup electronically.

## Boot evidence

A dedicated pinned SSH host identity matched. The board and cooling device-tree properties matched the image. The kernel reported the expected four fixed cooling outputs. A RAM-only ARM diagnostic checked the boot ID, both root and effective payload digests, the tach producer and the storage layout before returning success.

The physical overlay was ext4 on loop0. An earlier SD image had used F2FS. The reported backing path was `/mmcblk0p2`. The new reader checked the backing block device through LOOP_GET_STATUS64, with offset 4,718,592 bytes and 203,776 sectors remaining. The lower layer was SquashFS on partition 2. See [firmware PR 53](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/pull/53).

## Fan observations

Three successive publications arrived about 1.057 seconds apart. Values are RPM estimates using the legacy pulse conversion. Channel order does not establish physical fan location.

| Publication | Channel 1 | Channel 2 | Channel 3 | Channel 4 |
|---|---:|---:|---:|---:|
| A | 4625 | 4525 | 4550 | 4525 |
| B | 4550 | 4475 | 4500 | 4500 |
| C | 4575 | 4500 | 4525 | 4475 |

## Two short wall-power observations

Each window contains 91 meter readings over approximately 45 seconds. The meter identity was checked before and after each window.

| Window | Mean W | Range W |
|---|---:|---:|
| Before the power cycle | 104.142 | 100.6 to 108.1 |
| After SD startup | 15.288 | 15.1 to 15.6 |

The mean fell by 88.854 W. The SD window exceeded 15 W by 0.288 W. Neither trace separates individual rails or fans. The post-boot interval precedes the tach freshness check. This was a cold boot into a different environment. It does not demonstrate a standby transition, ASIC shutdown, sustained power, performance per kWh or a wake cycle.

A later [watchdog ownership observation](sd-cooling/watchdog-owner.md) identifies the Linux service holding the device and documents the exposed CPU power controls.
