# G1 Mini ASIC architecture: evidence and limits

The Mini's firmware-visible accelerator is a register-mapped work and result engine with a repeated 16-position setup interface. The physical hashboard has one visible lidded `G22` package. Nano Labs identifies the G1 Mini's accelerator family as Cuckoo 1.0 and describes Cuckoo 1.0 as a 22 nm, high-bandwidth-memory Nano FPU 1.0 design. None of the available evidence identifies the number of internal compute engines, memory channels, memory dies, or graph-memory capacity in this Mini.

## Evidence levels used here

- **Physical observation:** a board photograph or saved hardware execution record.
- **Instruction evidence:** an operation decoded from a pinned stock or experimental MCU image; it does not mean that each bus transaction was externally probed.
- **Manufacturer statement:** Nano Labs' product disclosure, without treating its general architecture illustration as a G22 floorplan.
- **Interpretation:** a proposed function that fits several observations but lacks a defining register specification or physical trace.

## Functional path

```mermaid
flowchart LR
  Host[H3 host\nCMD00 work] --> MCU[G22-side RV32 firmware\nUART parser and control]
  MCU --> Setup[Shared reset/gate\nand 16 paired A/B layouts]
  Setup --> Controller[Global register controller\n0x41000000 family]
  MCU --> Work[64 work stores\nmetadata and descriptor]
  Work --> Controller
  Controller --> Run[RUN write]
  Run --> Unknown[[Unresolved physical implementation\ncompute, graph memory, interconnect, PHY]]
  Unknown --> Ready[READY bit]
  Ready --> Result[Nonce plus 42 proof words]
  Result --> MCU
  MCU --> HostResult[CMD04 result to host\nCMD05 acknowledgment]
```

The boxes describe the **software-facing path**. They do not imply that the 16 setup positions are 16 physical memory channels or 16 engines.

## What the MCU does

1. The A4 operating-mode path performs shared gating/reset, then `g1_init_asic_banks()`: one shared setup store, a first pass across 16 paired A/B addresses, waits and control transitions, then a final B pass. The complete initializer has 817 32-bit stores in the reconstructed sequence. No per-position status is read within that routine.
2. Mode-one setup writes shared control words including `0x41000080 = 42`, and clears the result-ready word. A value of 42 is consistent with the proof's 42 edges but does not identify the internal circuit driven by that register.
3. For one job, the firmware stages four metadata words, 59 descriptor words in descending MMIO address order, and a final fragment: 64 word stores. It samples a separate progress word and writes `1` to the global RUN register.
4. It waits for READY bit 0, then reads two nonce words and 42 proof words from the global output window, clears READY, and serializes a 186-byte result frame.
5. Stock firmware compares repeated progress samples for its watchdog. A changed value signals progress to that software; the register is a step code within one graph, and hangs occur at step 13. What each step does physically is unknown. [Performance controls](g22-performance-controls.md)

In the December 4 Stage E record, a custom A4-phase initialization path reached its ARM witness, received one exact 260-byte work frame, showed a witness written after the RUN store returned, and emitted a complete 186-byte result. An independent verifier accepted the returned nonce and 42-edge Cuckatoo32 cycle for that work. The same pinned work was also used in Stage D, so the identical proof is not an independent second challenge. Stock-compatible early startup had already run before the custom handoff; this is not evidence of cold-boot ASIC initialization. The full result payload was absent from the custom image and host executable, strongly attributing it to the ASIC result path. Individual ASIC bus cycles were not externally captured.

## Physical boundary

The photographed board shows one lidded G22 package, a 27 MHz-marked Y1, local NOR and EEPROM, and regulator components. Exterior photographs do not reveal the die stack, memory capacity, or destination of Y1. The black H3 board's DDR3 is **host memory**, separate from the accelerator's disclosed high-bandwidth memory. The small NOR on the green board is nonvolatile storage, not demonstrated graph memory.

Nano Labs states that Cuckoo 1.0 has a proprietary high-bandwidth memory chip and bandwidth up to 2.27 Tbps. Its broad Nano FPU diagram depicts cores, a Smart-NoC and memory controller. These are useful manufacturer-level constraints; the filing supplies no address-to-block mapping for the Mini. See [Nano Labs' 2025 Form 20-F](https://ir.nano.cn/static-files/fbb27964-5eda-4a74-b2a2-b21bf528042a#page=62) and [its Nano FPU architecture discussion](https://ir.nano.cn/static-files/5e815ac6-17d1-46c2-a609-4ba01e4dd15b#page=120).

## Algorithmic stages versus observed hardware

A valid Cuckatoo32 result requires 42 returned edge indices to form a cycle for the submitted pre-pow and returned nonce. [Grin's PoW description](https://github.com/mimblewimble/grin/blob/master/doc/pow/pow.md) and [John Tromp's Cuckoo reference](https://github.com/tromp/cuckoo) describe generation, trimming and cycle finding as algorithmic approaches. The G22 record exposes none of those as separately named physical stages. It exposes one global RUN/READY/result path, without an A/B index in the job or proven result tag. See the [internal topology hypotheses](internal-topology.md) and [experiment priorities](topology-experiments.md).

An archived **different-pre-pow** work frame has a valid offline GPU fixture proof; the Stage E proof fails verification against that different work. This supplies a mathematically discriminating future work challenge, not a second G22 execution or evidence of A/B physical topology.

## Strongest model and what remains open

The best supported model is a memory-intensive Grin work engine behind a global controller, with a repeated A/B setup interface that may configure memory-facing timing, alignment, calibration, or another repeated datapath. The packed narrow fields and staged writes make a PHY/controller interpretation plausible, but no checked public IP map matches the offset set, values, access order and control sequence as a whole. A single matching constant does not establish IP identity.

Missing evidence: an original G22 register specification or per-position diagnostic, a package drawing or die analysis, an attributable memory-geometry readout, or revision-matched board routing through the package boundary. A second distinct work vector would strengthen job-to-proof attribution but would not by itself count physical engines or memory channels.

## Saved evidence

The detailed instruction/site inventories and archived hardware receipts remain in the local project workspace, not in this research repository: `outputs/g1mini-asic-bank-investigation-20261129/`, `outputs/g1mini-mcu-reconstruction-05-runtime/`, `outputs/g1mini-global-asic-control-investigation/`, `outputs/parallel-engineering/hardware/analysis/stage-e-v2-proof/`, and `outputs/asic-architecture-research/`. The [source-evidence appendix](../appendices/source-evidence.md) explains this distinction.
