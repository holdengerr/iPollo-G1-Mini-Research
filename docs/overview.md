# Overview

The iPollo G1 Mini mines Grin with the Cuckatoo32 algorithm. It has two boards: a black controller board that runs Linux, and a green hash board with the mining chip.

```mermaid
flowchart LR
  psu[12 V supply] --> ctl & hash
  subgraph ctl[Controller board]
    h3[Allwinner H3, Linux] --- mem[256 MB DDR3, 16 MB flash]
    h3 --> fan[4 fan outputs]
  end
  subgraph hash[Hash board]
    subgraph g22[G22 package]
      mcu[RISC-V controller] <--> eng[Mining engine and graph memory]
    end
    mcu -->|private I2C| reg[ISL68127 regulator]
    reg -->|core and memory voltage| g22
  end
  h3 <-->|serial, 4 Mbaud: work and results| mcu
  h3 -->|I2C: load firmware, read registers| mcu
```

The drawing shows roles, not chip layout. How many dies, engines or memory channels are in the package is UNKNOWN.

## How it mines

1. Linux gets a job from the pool and sends it to the G22 in a 260-byte frame.
2. The controller writes the job to the engine's registers and starts it.
3. The engine searches one graph after another, about 1.67 a second at the installed setting. About one graph in 42 holds a proof.
4. The controller sends each proof back in a 186-byte frame. Linux checks it and submits it.
5. If the engine hangs, the controller resets it. That happens about 1.5 times a minute.

## Power states

| State | At the wall |
|---|---:|
| Mining | about 102 W |
| Clocks held, full fans | 23.4 W |
| Standby | about 9.9 W |

MEASURED on one unit. [Details](hardware/physical-standby.md)

## Read next

[Confirmed findings](reverse-engineering/confirmed-findings.md) · [Open questions](reverse-engineering/open-questions.md) · [All pages by subject](README.md)
