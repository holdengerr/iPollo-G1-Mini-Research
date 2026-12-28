# Switching off the core and memory rails: what is known and the next test

Research and a proposal. **No rail has been switched off.** Labels: **measured**, **photo**, **datasheet**
([Renesas FN8748](https://www.renesas.com/en/document/dst/isl68127-datasheet) Rev. 2.00), **inferred**, **modeled**, **open**.
Measurements are in [Stopping compute, regulator access, fans and standby power](physical-standby.md).

## Short answer

- The regulator can switch each output off on command, but not with its installed setting. One volatile setting has to change first.
- The regulator stays reachable with outputs off (datasheet). The G22 is its only bus master found, so the question is whether **the G22** keeps running. That is still open.
- The hash board has three small converters outside this regulator. They make a surviving G22 possible, not certain.
- Expected standby with both outputs off is about 6 to 7.5 W (modeled), against 9.9 W today.

## Power domains

| Domain | Source | What it feeds | Evidence |
|---|---|---|---|
| Core, 1060 mV | ISL68127 page 1, smart power stages | ASIC logic. Perhaps also the G22 processor | Output and wall power follow it: measured. Processor: open |
| DDR, 1480 mV | ISL68127 page 0 | Memory, by firmware label | 0.3 A with clocks held: measured. Load: inferred |
| Three small converters | `UM1` with 2.2 µH `LM14`, `UM9` with 4.7 µH `LM13`, `UM8` with 4.7 µH `LM15` | Unknown. The regulator needs 3.3 V, the G22 flash is a 1.8 V part | Parts and positions: photo. Voltages and loads: open |
| Host contact `1.8V` to hash board `VDDR` | Carrier board | Unknown | Labels: photo |
| 12 V | Input | Power stages, fans | Labels: photo |

![UM1 and UM9 with their inductors, near the host connector](../../assets/crops/hashboard-converters-um1-um9.jpg)
![UM8 with its inductor, beside the regulator header](../../assets/crops/hashboard-converter-um8-con1.jpg)

`UM1` and `UM9` sit next to the G22's own capacitors, and all three are drawn as separate supplies. So the G22 has at least one supply besides
core and DDR (inferred). Whether that is its processor supply or only its I/O and PLL supply cannot be read from photos. The
processor kept its tick rate with the core at 860 mV (measured), which fits either case.

## Regulator control

| Fact | Evidence |
|---|---|
| `ON_OFF_CONFIG` is `16h`: the enable pins decide, `OPERATION` is ignored | Measured. Also the datasheet default, p. 25 |
| `1Eh` requires the pin **and** `OPERATION`, and `OPERATION` is per output. So each output gets its own off command | Datasheet, p. 24–25 |
| Neither setting is stored unless a store is requested. Removing 12 V restores `16h` | Inferred from the datasheet's configuration loading |
| With both enables low the controller draws 11.4 mA instead of 90.5 mA at 3.3 V, and its PWM outputs go high-impedance | Datasheet, p. 10 and 19 |
| It takes PMBus commands before any output is enabled | Datasheet, Figure 27 |
| Both outputs have the same on delay (200 µs) and rise time (500 µs), so they come up together | Measured settings |
| Outputs should be off when settings are changed. `OPERATION` is an exception, `ON_OFF_CONFIG` is not | Datasheet, p. 23. The proposal departs from this, see below |
| An undervoltage trip is not a usable off switch. It latches, and `CLEAR_FAULTS` does not restart an output | Datasheet, p. 25 |

## Is there another way to switch or recover the rails?

| Path | Finding |
|---|---|
| Linux to the enable pins | None found. Host `EN1` meets a contact marked `NC` (photo) |
| Linux to the regulator bus | None found. Only the G22 pair crosses |
| **`QM1`, an NPN transistor (`1AM`) between G22 traces and the regulator side** | **New candidate.** `RM41` leads to it from the G22 side, and three traces with `RX49` and `RX50` run on toward the regulator header (photo). It could be an inverting enable driver, but also an alert or power-good stage. Endpoint not followed |
| Header `CON1`: `SDA`, `SCL`, `SALRT`, `EN0`, `EN1`, `GND` | Reaches the regulator without the G22. Bench tool only, needs the case open |
| Control board header `PWR_SCL`, `PWR_SDA`, `GND` | **New.** Its name suggests an I2C link to a controllable 12 V supply (photo). If this unit's external 12 V supply has no such connection, it cannot help. What is connected, and which H3 bus it uses, is open |
| Control board `EN1` to `EN3`, `PLUG1` to `PLUG3` | One enable and one presence signal per hash board connector (photo). `EN1` ends at the carrier's `NC` contact, so it switches nothing here |
| Removing 12 V | Restores everything |

![Signal labels on the control board's solder side](../../assets/crops/host-board-signal-labels.jpg)

If `QM1` does drive the enables, a G22 pin going high would switch them off, and a G22 that loses power would let them come back. That
would be a switch with built-in recovery and no regulator setting to change. No firmware use of it was found: G22 port pin 0 is released at startup and its
purpose is unknown. **Do not toggle unknown G22 pins to find out.** With the unit unplugged, a continuity check from the `QM1` collector to `EN0` and `EN1` answers it.

![QM1 with RX49, RX50 and RM41](../../assets/crops/hashboard-qm1.jpg)

## Where the 9.9 W goes

Wall readings, clocks held or G22 in reset, fans at 100 %:

| State | Core 1060 mV | Core 860 mV |
|---|---|---|
| Clocks held | 23.4 W | 19.1 W |
| G22 in reset | 16.0 W | 14.5 W |

With clocks held the regulator reported 10.2 W and 6.4 W core output. That is 3.8 W of output for 4.3 W at the wall, so about 89 % conversion.
Reset then removes 4.6 W at 860 mV.

| Part of the 9.9 W | Estimate | Basis |
|---|---|---|
| Core rail in reset at 860 mV | 2.5 to 3 W | Modeled from the table |
| Regulator controller while enabled | up to 0.3 W, 0.04 W disabled | Datasheet |
| DDR output | up to 0.5 W | 0.3 A at 1480 mV with clocks held. Not known in reset |
| Everything else: Linux board, fans at their floor, small converters, 12 V supply loss | 6 to 7 W | Remainder |

The fans take 4.2 to 4.6 W more at 100 % than at the floor (measured). Their absolute use at the floor is not measured. Three idle Linux cores account for only 0.09 W (measured).

**So switching both outputs off should bring standby to about 6 to 7.5 W.** Below 7 W is plausible, not assured, and the next saving after that would have to come from the Linux board, the fans or the 12 V supply.

## Proposed test

**Purpose:** find out whether the G22 survives without the core and DDR outputs, and what the wall saves.

Both outputs go off together, using the regulator's both-pages selection. That is the state the G22 sees at every power-on, before the regulator starts.
Core off with DDR still on is not, so single outputs come later, if at all.

| Step | Action | Expected | Stop if |
|---|---|---|---|
| 0 | Optional, unplugged: `QM1` collector to `EN0`/`EN1` | Continuity or none | |
| 1 | Clocks held, fans 100 %, cooled. Set `OPERATION` on for both, then `1Eh`, read back, return to `16h` | Neither output moves by 25 mV | Any output moves, any failed transaction |
| 2 | Both off for 1 s, then on | Both below 100 mV, G22 counter runs, wall falls from about 23.4 W to about 11 to 12 W (fans at 100 %, core at 1060 mV before) | G22 silent for 10 s |
| 3 | Only if 2 passed: off for 60 s with wall power logged | Steady reading | Any output fails to fall or return |
| 4 | Reload the G22, verify 1060 and 1480 mV, one accepted share | As after standby | |

**Fault conditions and recovery**

- G22 alive: outputs back on, `16h` restored, both voltages verified.
- **G22 lost: software cannot recover it.** `OPERATION` stays off in the regulator. Linux keeps running with fans at 100 %. Remove 12 V for 30 s.
- No protection limit is changed, nothing is stored, and the undervoltage trip is not used.

**Known departure:** `ON_OFF_CONFIG` has to be written with the outputs on, because switching them off first is the thing being tested. Step 1 exists to check that this alone is harmless.

**Needed first:** the attended test program now has a both-outputs mode, which passes against a stand-in regulator only. Still needed: a person beside the miner who can remove 12 V. About 30 minutes.

**What it decides:** if the G22 survives, rail shutdown can become a deeper standby state. If it does not, the present 9.9 W state is the lowest one with
software recovery, unless `QM1` turns out to control the enables.
