# Which regulator temperature would a G1 Mini report?

This is a component-level interpretation of board photographs and the Renesas documentation. No register was read or changed for this note.

## A temperature per output, with a configuration dependency

The photographed board has six ISL99360 FRZ stages at UP01 through UP06. Five are aligned and one is offset. The [ISL99360 product description](https://www.renesas.com/en/products/isl99360) specifies an 8 mV/°C monitor. That slope describes the analog output of a stage. It is not a multiplier for the controller's digital readback.

In the smart power stage topology on [FN8748 page 15](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=15), stages on each output share that output's temperature monitor. The reported reading represents the **hottest stage in that group**. The controller's voltage conversion is configurable. If the G1 uses that arrangement, a single reading cannot identify which stage is hottest. The stage grouping, monitor wiring and conversion settings remain unverified.

[Pages 42–43](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=42) distinguish the paged stage reading 8Dh from the global remote-diode readings 8Eh and 8Fh. The latter depend on diode mode. Do not count those three command numbers as three independent physical sensors. None substitutes for the two G22 ADC channels.

## Warning, fault and regulation are separate observations

- [Pages 31–32](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=31) describe paged two-byte Direct limits 4Fh for stage overtemperature fault and 51h for warning. Their documented defaults are 125 and 2000 respectively. The warning default can exceed the fault default. A prior warning cannot be assumed. Neither default establishes the installed settings or a safe test temperature.
- [Pin definitions and fault behavior](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=4) distinguish TWARN (pin 15) from PG0 and PG1 (16 and 17). Warning alone does not disable the outputs. Power-good deassertion can reflect loss of regulation, so it does not certify discharge.
- The G.CON1 silkscreen includes SALRT. [Voltage faults also signal SALRT](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=17). The label does not identify a dedicated temperature alarm or establish electrical continuity to the controller.

## Which observation changes the decision?

A board-specific configuration export showing TMON mode, scaling, channel assignments, warning and fault thresholds, retry policy and phase allocation would distinguish the sensing options without a powered intervention. For live attribution, require a verified existing page, acknowledged complete reading and an independent observation of the associated output. A missing warning cannot authorize continued operation after loss of G22 temperature.

[Pages 12–13](https://www.renesas.com/en/document/dst/isl68127-datasheet#page=12) allow arbitrary phase allocation and optional load-dependent phase shedding. Photo geometry alone cannot establish a five-plus-one assignment. Even known allocation would not establish the active phase count during a particular measurement.
