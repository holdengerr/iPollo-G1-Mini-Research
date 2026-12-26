# MCU adapter identity and the two temperature client entries

## Running G1 Mini, December 26

A read-only metadata observation, uptime 263448.38 through 263448.39 seconds, identified /dev/i2c-0 as a direct root-owned character node with mode 0600, one link and device number 89:0. The parent was a root-owned 0755 directory on the same filesystem. Filesystem and inode identities agreed before and after the observation.

Eight matching sysfs object identities connected the character entry to the i2c-dev class, adapter 0, platform controller 1c2ac00.i2c, mv64xxx_i2c driver and device-tree node i2c@01c2ac00. The MCU address used by the loader had no 0-007e kernel client entry. That finding says nothing about MCU response or competing userspace descriptors.

Receipt SHA256 6ed108f6e56e8db5d6b48a64a80b9095ca84bea73a4cc05928f5470a56487fcf.

## What the client directories mean

The 0-0049 and 0-004b client directories were present. The driver comparison was inconclusive for both addresses. Earlier December 4 observations found neither driver link nor temperature input. A later attempt to resolve current driver registration stopped at the controller before connection and contributed no readings.

The archived stock tree declares national,lm75a at both addresses under three separate controllers. This identifies a software description only. No result here establishes physical population, address response, sensor placement, calibration or temperature under load.

Driver binding is an active experiment. The [upstream Linux 4.14 driver](https://github.com/torvalds/linux/blob/v4.14/drivers/hwmon/lm75.c#L283-L371) reads configuration and can write a modified configuration at probe. For the [TI LM75A, sections 7.5.4 and 7.5.5](https://www.ti.com/lit/ds/symlink/lm75a.pdf), even reading a register can clear an asserted overtemperature output in interrupt mode. The installed device types, configuration and output routing are unknown. Neither a forced driver bind nor an unreviewed temperature read is a passive presence check.

No adapter or sensor was opened during this observation. No observation here establishes that either client supplies the cooling controller.
