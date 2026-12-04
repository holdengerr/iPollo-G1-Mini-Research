# G1 Mini ASIC register atlas

This is an **MCU-visible** map reconstructed from pinned G-2.54 instructions and the controlled Stage E image. Names such as RUN or READY describe how firmware uses a word; they are not vendor register names. All listed direct accesses are aligned 32-bit loads or stores in the recovered paths. The [address-level CSV](asic-register-atlas.csv) expands the indexed windows and includes access PCs, direction, source-record IDs and confidence for 822 distinct numeric operands. That count includes diagnostic-only reads and does **not** mean 822 implemented functional registers.

PCs identified as **saved** use the local Ghidra `ram:` convention; subtract `0xd000` for the corresponding loaded application PC. The address-level CSV follows that saved-PC convention. The atlas covers recovered paths, not the whole address space.

| Address or family | Exact observed firmware behavior | Proposed meaning and confidence | Missing evidence or contradiction |
| --- | --- | --- | --- |
| `0x40010054` | One `sw 3` before both indexed passes; saved PC `0x2296a`. | Shared setup; **high** for order, **open** for bit function. | No field map or readback. |
| `A_i = 0x40100000 + (i<<16)`, `i=0..15` | 47 stores per index to 37 distinct offsets, including `+0x008`, `+0x300/304/308`, packed `+0x80c..954` and staged `+0xad0/ad4`. | Repeated configuration layout; **high** for software operation, **low to medium** for a memory-facing timing/PHY interpretation. | No per-index result; published DDRC/PHY maps conflict on offsets, permissions or order. |
| `B_i = 0x41108000 + (i<<16)` | Write `+0x004=0x010b0001` before each A configuration; after all A indices, write `+0x004=0`, `+0x008=0x28040a0a`, `+0x058=0x00600060` for each index. | Opening/closing bracket and final configuration; **medium** for sequence, **low** for enable/reset identity. | No B status poll; a superficially similar published PHY trigger does not accept the Mini value and order. |
| `0x400000a0/a4` | Reset routine clears and sets bit 6 at `+a0`; writes `0`, `0xffff`, `0xffffffff` at `+a4`, with gates and spins. | Gate/reset controls; **medium**. | Bit-to-domain and physical pin mapping unknown. |
| `0x40000100/104/108`, `0x40000118/11c/120` | Startup/governor clock writer stores scalar-dependent triplets and reads the first result. | Clock controls; **high** for software use, **open** for destination. | Does not assign a particular A/B position, PHY, or compute domain. |
| `0x4100000c..20`, `+0x34`, `+0x80`, `+0xb0` | Mode-zero/one constants. Mode one writes `+0x80=42`; READY `+0x84` is cleared four times. | Global mode setup; **high** for operation, **open** for most fields. | V240 zero mode can write `255` at `+0x80` yet still extract 42 proof words, so the value is not established as a proof-length register. |
| `0x41000028/2c/90/94` | Four work-derived metadata words in fixed order; `+0x28/+0x2c` can later receive additive updates. | Job metadata/control; **high** for input role, **open** for individual fields. | No independent hardware field definition. |
| `0x410002e8 - 4i`, `i=0..58`, then `+0x2ec` | 59 descriptor words written in descending address order plus final two-byte fragment. | Work ingress window; **high**. | Does not distinguish ASIC register file, SRAM, FIFO or memory-side storage. |
| `0x41000030` | Sampled after G-2.54 staging, before RUN; repeated values compared by watchdog. V240 samples after RUN. | Progress indicator in stock software; **high** for use, **open** for units/event source. | No established monotonicity, reset behavior or read side effect. |
| `0x41000000` | `sw 1` to launch or retrigger work; Stage E observed a later witness written after the store returned. | RUN/start request; **high** for use, **medium** for command interpretation. | Command queue depth and internal start boundary unknown. |
| `0x41000040/44` | Count/rate baseline and delta calculations in original software. | Counter/rate inputs; **high** for software use, **open** for counted event. | No physical event correlation. |
| `0x41000084` | Poll bit 0 before collection; clear after collection and during setup/recovery. | Result-ready and acknowledge interface; **medium** hardware interpretation. | Snapshot coherence and clear side effects untested. |
| `0x4100008c`, `+0x88`; `0x41000100+4i`, `i=0..41` | Two identity words then 42 proof words read after READY; serialized into CMD04. | Nonce/result window; **high** for software role. | Individual reads not externally bus-probed; no index or generation tag. |
| `0x41200000/+10/+14` | Startup/runtime sensor loop writes control, reads masked `0x3ff`, clears word. | ADC/sensor path; **high** for software use, **open** for physical sensor. | Rail and placement untraced. |
| `0x4f000280/284/308/078/010` | Selector/data command path, status polling and temporary phase change. | Separate controller-mediated transaction. | Not shown to alias the direct ASIC windows or an external connector. |

The bank initializer performs 817 word stores per invocation: one shared store, 752 A stores and 64 B stores, with 48 timer waits and 16 software spins. These are **firmware operation counts**, not installed channel or engine counts. Its paired 16-position layout does not map a position to a memory die, physical link, compute engine or board location.

## Indexed-group interpretation

The same constants are written to every `i=0..15` position. Confidence below refers to the proposed **purpose**; the decoded stores and their order have stronger instruction evidence.

| Group | Demonstrated sequence | Supported interpretation | Contradiction or gap |
| --- | --- | --- | --- |
| `B_i+0x004` | `0x010b0001` before A, then `0` in the all-B second pass. | A per-position bracket or gate is plausible; exact enable/reset meaning is **low confidence**. | No per-position status poll. The tempting STM32MP1 PHY PIR mapping reserves some bits set by the Mini value. |
| `A_i+0x800/804/850/b38` | Temporary `+0x800` value, wait, later clear and `+0x804=0x100000`; `+0x850=0x4444`. | Staged phase or latch selection is **medium confidence**; electrical function remains **low**. | No readback or correlated physical signal. |
| `A_i+0x80c..954` | Repeated packed narrow values, including 7-bit slot patterns and four-register groups. | Timing/alignment coefficients, possibly memory-facing, are **plausible**. | The same packing can serve custom compute routing. Compared published delay maps place fields at different offsets. |
| `A_i+0xad0/ad4` | Coordinated first values followed by second values. | Parameter staging is **medium confidence**; physical function is **low**. | No observed latch event between the pairs; one candidate AMD map makes `+0xad4` read-only. |
| `A_i+0x300/304/308`, `+0x008` | Two `+0x300` zero-to-one transitions under changed settings, with waits and `+0x008` changing from `1` to `4`. | Staged apply/activation is **medium confidence**. | No training-complete observation; an AMD map has a read-only word at a Mini write offset. |
| `B_i+0x008/058` | Written only after every A first pass, following B clear. | Final coordination/configuration is **medium confidence** for order and **low** for function. | No final B trigger or feedback. |

This is a fixed programming recipe, not a firmware adaptive-training loop: the routine does not read a per-index result and alter its next value. Hardware may have autonomous training, but the current evidence does not show its completion or assign it to these positions.

## Transient writes versus final software values

A reproducible projection of the original store-site inventory shows 52 static store sites: one shared, 47 A and four B. Across 16 positions these execute 817 stores to 641 distinct numeric addresses. Six indexed offsets receive **different values** within one invocation:

| Offset | Values in software order | What it constrains |
| --- | --- | --- |
| A `+0x008` | `1 → 4` | A final value of 4 hides a prior state. |
| A `+0x300` | `0 → 1 → 0 → 1` | Two zero-to-one transitions are issued; exact command meaning is unknown. |
| A `+0x800` | `0x780 → 0` | The early value may have a lasting latched effect despite the later zero. |
| A `+0xad0` | `0x01008040 → 0x0365b2d9` | Both packed-value phases are part of the recipe. |
| A `+0xad4` | `0x40 → 0xd9` | Changes with A `+0xad0`; no intervening status read explains the coupling. |
| B `+0x004` | `0x010b0001 → 0` | All 16 nonzero B writes precede every B zeroing write. |

Three further A offsets receive same-value repeats: `+0x80c`, `+0x304`, and `+0x308`. This is a **last software write** analysis, not hardware readback: the target may latch, self-clear, alias or broadcast. All positions receive the same constants; the MCU does not adapt this recipe from per-position feedback. [Internal topology assessment](internal-topology.md).

## Third-party IP comparisons

Published DDR controller/PHY material from ST, AMD, NXP and Rockchip has isolated offset or value similarities, and a [Gaisler delay datasheet](https://amstel.estec.esa.int/tecedm/ipcores/FTADDR-Datasheet_v1.pdf) has comparable packed 7-bit slots. The Mini sequences fail a direct-match test requiring multiple offsets, field definitions, access permissions, constants **and** control/status order. For examples, [STM32MP1 DDR register definitions](https://github.com/ARM-software/arm-trusted-firmware/blob/master/include/drivers/st/stm32mp1_ddr_regs.h) do not permit some Mini B opening bits in the corresponding PHY word, while [AMD DDRC](https://docs.amd.com/r/en-US/ug1087-zynq-ultrascale-registers/DDRC-Module) would make some Mini writes land on read-only locations. The matches support a possible *class* of function, not an IP identity.

The local evidence and reproducer are `outputs/g1mini-mcu-reconstruction-03-direct/`, `outputs/g1mini-asic-bank-investigation-20261129/`, and `outputs/asic-architecture-research/register-atlas/`. The Stage E result establishes that the full prescribed A4 setup path can precede a valid proof on its tested boot history; it does not isolate an individual register's contribution.
