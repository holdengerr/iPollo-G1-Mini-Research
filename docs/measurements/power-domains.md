# Linux supply registrations on one running G1 Mini

## 2026-12-26 UTC

The question was whether Linux already exposed an independent compute supply or an Industrial I/O measurement device. The observation used the existing boot with host and boot checks. No service commands were issued.

At uptime 261840.29 to 261840.31 seconds, the regulator class contained four entries. Three distinct device-tree associations matched vcc3v0, vcc3v3 and vcc5v0. The IIO devices directory existed and contained zero entries.

| Active tree description | Comparison with archived tree |
|---|---|
| vcc3v0, vcc3v3, vcc5v0 | Fixed supplies, equal minimum and maximum at 3.0, 3.3 and 5.0 V respectively. No status or gpio property. |
| ahci-5v and usb0-vbus through usb2-vbus | Fixed 5 V, disabled, gpio property present. |

The active tree also matched four PWM pin descriptions (PA6, PG9, PG11, PG12) with period and duty fields of 40000 and enable and state fields of 1. The reset1 through reset3 nodes matched PD3 through PD5. These are boot descriptions. They establish neither live duty nor physical reset, enable or power-good wiring.

First receipt SHA256 9c0ac2e56c593a5a5a951ed7052e1eea674f42ac79cdf305c0b84fafb83d04ce.

## Fourth registration

At uptime 261991.21 seconds, two consistent metadata passes isolated the remaining entry by excluding the three distinct supply associations. Its canonical symlink and device/inode pair matched the regulator below the reg-dummy platform device. Its parent matched that platform device directly and via the platform bus. Its driver matched reg-dummy. Neither class entry nor parent had an of_node association. This identifies the Linux software placeholder described by the [upstream 4.14 driver](https://github.com/torvalds/linux/blob/v4.14/drivers/regulator/dummy.c#L33-L76). The running system supplied the identity evidence independently of the source comparison.

Second receipt SHA256 6e06d1da0a4481c82221388cb4534e73417553c954966c52bf962132a3f483aa.

## Consequence

All four entries are accounted for. Neither the regulator class nor IIO identified an independent compute-rail measurement or shutdown path on this boot. This does not exclude other interfaces or unregistered board controls. No electrical state, regulator value, bus transaction, fan change, shutdown, wall energy or mining performance was measured. Further work should distinguish fresh G22 transactions from cached replies before using the bridge as evidence of rail state.
