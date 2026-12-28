# G1 Mini onboard PWM device identity

One physical read-only observation on December 26, 2026 at 06:14:18 to 06:14:20 UTC, same boot, target uptime 261338.54 seconds at both metadata boundaries. The timestamps share a centisecond bin. This does not measure driver timing.

| Node | Character major | Minor | Character and class object identical | dev, uevent and subsystem |
|---|---:|---:|---|---|
| /dev/pwm1 | 246 | 0 | yes | match |
| /dev/pwm2 | 246 | 1 | yes | match |
| /dev/pwm3 | 246 | 2 | yes | match |
| /dev/pwm4 | 246 | 3 | yes | match |

## Evidence and method

The installed gpio-pwm.ko matched SHA256 84aa406eab14cc9e4640b05c46baae19069bbbfb3d428c693cdcdced68246d94. In the ARM object, alloc_chrdev_region at 0x6cc uses pwm and first minor zero. __class_create at 0x778 uses gpio-pwms. device_create at 0x7c0 uses pwm%d. The string references are .LC13, .LC14 and .LC16 respectively. The major is assigned at boot.

The monitor checked the character section of /proc/devices before and after the observation. It rejected symlinks explicitly using readlink, required root-owned single-link character nodes and compared metadata before and after. For each device it compared the resolved inode and filesystem of /sys/dev/char/M:m with /sys/class/gpio-pwms/pwmN, then checked the dev field, uevent major, minor and name, and subsystem identity. The platform driver module link matched /sys/module/gpio_pwm. The original host, boot, module and helper pins matched at both boundaries. No device was opened and no PWM setting was requested.

Use per-boot character registration and compare opened device identity before issuing commands. Do not hard-code major 246. A virtual class object does not establish which fan responds or which tach input corresponds to it. Physical polarity, stall floor, response to individual duty changes and cooling during loss of control remain unmeasured by this observation.

Sanitized original result SHA256 65f7f841a53c351671bdc221cbee957b5fac2f80f5c9efe98e51905e4a954b5f. Related implementation is in holdengerr/iPollo-G1-Mini-Custom-Firmware#52.

## Independent tach input observation

On December 26, 2026 at 06:17:53 to 06:17:55 UTC the running helper held four distinct read-only descriptors. Two observations agreed at target uptime 261553.37 seconds. Both fell in one centisecond bin.

| Helper input index (1-based) | GPIO | Observed file descriptor | Access |
|---|---:|---:|---|
| 1 | 17 | 3 | Read only |
| 2 | 16 | 4 | Read only |
| 3 | 21 | 5 | Read only |
| 4 | 20 | 6 | Read only |

The helper ELF SHA256 was 859930671fb670d624f329bd057acd7522dca40e62af5b7389a0982acf6edbbc. The array at 0x102d0 and descriptor loop at 0x215a0 through 0x2167c establish its input order. The sampling loop counts rising edges and scales by 25. The observed descriptor numbers are local to this process. Do not hard-code them.

The observation bracketed the helper PID, birth ticks, parent, arguments, executable identity and host boot. It compared device and inode metadata for each already-open descriptor against the four distinct GPIO value files and checked octal access flags from fdinfo. The observer neither opened nor sampled any GPIO value. The input order does not prove that the PWM table above has the same physical ordering. It also does not establish edge acquisition, rotor speed, pulses per revolution, or thermal safety.

Original result SHA256 b3696fd4e85f286c8866f5c4c27c04fe6edf7f1b283e8fed07ce14af181ec7da.
