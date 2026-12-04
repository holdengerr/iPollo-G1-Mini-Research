# G22 internal-topology hypotheses

The Mini's original MCU exposes 16 paired A/B setup positions and a separate global work/result interface. Nano Labs reports a Cuckoo 1.0 high-bandwidth memory design and names its then-current architecture **FPU-2D**. Neither source maps an A/B index to a physical channel, engine, die or clock domain. The diagram therefore shows the **known boundary** and explicitly labels the proposed internal blocks.

```mermaid
flowchart LR
  MCU[Mining-side RV32 firmware] --> AB[16 paired A/B logical\nconfiguration positions]
  MCU --> G[Global work, RUN,\nprogress, READY and result words]
  AB -.-> D[[Unknown A/B decoder\nand physical destinations]]
  G --> X[[ASIC work controller\ninternal mapping unknown]]
  D -.-> M[[Memory-facing timing/PHY\nor compute configuration?]]
  X -.-> C[[Unknown graph-processing\nand cycle-search resources]]
  M -.-> C
  C -.-> H[[Manufacturer-reported\nhigh-bandwidth memory subsystem]]
  C --> O[Nonce + 42 proof words\nsoftware-visible result]
```

Solid arrows indicate an operation or data path established at the MCU-visible boundary. Dashed arrows are architectural hypotheses. The diagram does not assign the manufacturer's generic Smart-NoC/HBM-3D illustration to the photographed G22 package.

## Evidence-ranked alternatives for A/B

| Model | Why it fits | What is missing or contrary | Current standing |
| --- | --- | --- | --- |
| Memory-facing timing or PHY slices | Repeated packed 7-bit and 9-bit values, two A apply-like transitions, an all-B second pass, and manufacturer-reported high-bandwidth memory. | No named fields, per-position status, signal trace, or direct published IP map. Packed values can serve custom logic. | **Plausible class**, not a physical count. |
| Logical contexts of fewer shared blocks | The regular `0x10000` stride and identical recipe can be decoded into contexts while hardware is shared. | No alias readback, selector behavior or concurrency observation. | **Plausible**, unranked against separate links. |
| One physical memory link per index | Pairing and identical initialization fit independently replicated links. | No channel count, package pinout, per-index error/status or memory-geometry result. | **Possible; 16-link claim unsupported.** |
| Replicated compute timing/routing | Narrow coefficients and staged control writes could configure a graph-processing fabric. | No index-tagged work/proof result or compute-specific field definition. | **Possible; low confidence.** |
| Mixed wrapper | Separate A/B windows, two A transitions and B's delayed final pass suggest differing roles. | No observation assigns A or B to memory, compute, clock or coordination. | **Possible; low confidence.** |

## New write-order constraint

The reconstructed initializer has 52 static store sites: one shared, 47 A and four B. Over 16 indices that is 817 stores to 641 distinct numeric addresses. Each index template contains 37 A offsets, three B offsets and the shared word. Only six indexed offsets receive **different** values during one invocation: A `+0x008`, `+0x300`, `+0x800`, `+0xad0`, `+0xad4`, and B `+0x004`. Three other A offsets receive repeated identical writes. A list of final software values therefore loses two A `+0x300` zero-to-one transitions, the temporary A `+0x800` setting, and the fact that every B nonzero `+0x004` write precedes every B zeroing write. It is **not** a physical register readback: fields may latch, self-clear, alias or broadcast. The complete order and original PCs are in the [register atlas](asic-register-atlas.md).

The fixed recipe has waits but no per-index read or feedback. It is not software adaptive training. Autonomous hardware training remains possible but unobserved.

## Bandwidth arithmetic is not a channel count

The disclosed **up to 2.27 Tbps** can be arithmetically matched by many hypothetical organizations. An ideal 1,024-bit aggregate interface at roughly 2.217 Gtransfers/s per bit could be 16×64, 8×128, 4×256 or another arrangement. The Mini's configured “2100 MHz DDR” setting has not been tied to the physical pin transfer rate, and the manufacturer's number may describe internal traffic. The proximity of these values does not identify 16 physical links. [Nano Labs product disclosure](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62).

## What could settle it

An original G22 register definition or factory diagnostic giving a **position-indexed result** and naming both a packed A field and a control transition would be the strongest non-destructive evidence. A matching package drawing or die image could then connect the index to a physical memory or compute resource. The saved support-archive and older-retail search did not recover such a diagnostic in its bounded corpus; this does not establish that none exists. The exact search scope remains in local project output `outputs/g1mini-g22-factory-diagnostic-search-20261129/SEARCH_RESULTS.md`.
