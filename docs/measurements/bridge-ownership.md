# Legacy bridge ownership on one G1 Mini

## Physical observation on December 26

A metadata-only check of the cooperative MCU lock found the following on the running miner at uptime 262760.50 seconds. Direct directory and file identity, owner, group, mode and link count agreed at both boundaries within the same centisecond bin. The directory and file shared a filesystem. Neither path was a symbolic link.

| Path | Object | Owner and group | Mode | Links |
|---|---|---|---|---:|
| /tmp | Directory | root and root | 1777 | 13 |
| /tmp/g1m-mcu-i2c.lock | Regular file | root and root | 0640 | 1 |

The observer used readlink and lstat. It never opened or locked the object. The mode interpretation was checked using known file permissions with the beta ARM Lua library in emulation. These metadata support compatibility checks only. They cannot establish which process held a lock or whether all clients cooperate.

Aggregate receipt SHA256 b964b2e6ce6a65b0dddac463457c67dc00360a090c2bcd4f8603efb8e840f1ad.

## Why the lock cannot establish sole ownership

The legacy [rail monitor](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware/blob/ef91483319ae11123f94f4942ff22b46f3bd18bb/src/miner/native/g1-railmon.c) opens the bus before taking the advisory lock, then locks each word separately. A waiting reader can have an open bus descriptor. The diagnostic reader takes the lock before opening the bus. A monitor launched later can therefore change the set of descriptors even while another client holds the lock.

The beta.1 startup script schedules a delayed launch in a background shell. It checks the miner PID file after the delay, without binding that check to the generation that scheduled it. The stop path addresses the monitor process and PID file. It does not explicitly retire the waiting shell. This is a possible race in the startup code. No live occurrence was measured.

A cold boot with the legacy launch paths disabled avoids adopting a running monitor. The offline cooling-only image disables the miner init, supervisor and both bridge helpers. It has no custom mining admission or physical startup qualification. Detection of changed files after overlay mount does not exclude previously opened descriptors or other programs.
