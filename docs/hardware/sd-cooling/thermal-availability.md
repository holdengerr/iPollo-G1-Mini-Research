# Temperature sources during G22 replacement

The cooling-only SD v4 image cannot supply an independent hashboard temperature through either of the two Linux driver paths examined. This conclusion concerns the shipped software configuration. The physical LM75A population remains unknown.

## Board client declarations

The retained device tree declares national,lm75a at 0x49 and 0x4b under each of three controllers. The six corresponding Linux client entries were unbound on the observed SD boot. Linux can create these entries from the tree alone.

In the matching Linux 6.12.71 build, CONFIG_HWMON=y and CONFIG_SENSORS_LM75=m. The LM75 driver is absent from modules.builtin. The verified SD image lower SquashFS contains no path matching lm75, including no lm75.ko or compressed variant. This explains why expecting the declared clients to supply temperatures out of the box was unjustified. A later overlay or manual driver load is outside the image check.

Loading that module would be an active experiment. In drivers/hwmon/lm75.c, lm75_probe enables a supply and reads configuration. lm75_write_config clears the shutdown bit and writes configuration when the value changes. The driver assumes nine-bit resolution and a 100 ms default sample interval for the LM75A entry. These are driver settings, not measured properties. No driver was loaded or sensor queried for this analysis.

## Controller die

CONFIG_SUN8I_THERMAL=y and System.map includes sun8i_ths_probe. The SD tree identifies an H2+ compatible board and contains no matching allwinner,sun8i-h3-ths node or thermal zone. The upstream H2+ Orange Pi Zero example includes sun8i-h3.dtsi, which describes the sensor at 0x01c25000 with calibration, clocks, reset and interrupt dependencies. It attaches that sensor to a CPU thermal zone. The example does not establish the miner's board wiring or exact silicon. A working CPU sensor would be useful for host thermal management but cannot establish ASIC temperature.

## Decision

Keep independent onboard cooling active. Do not credit unbound client directories, host die temperature, fan pulses or wall power as fresh ASIC temperature. Before a board sensor can cover a G22 reset, identify its physical location, supply, bus routing and alert behavior. A useful measurement must demonstrate continuing fresh conversions across reset, with measured sample age and a known relationship to the protected component. Earlier SD observations establish neither these conditions nor rail shutdown.
