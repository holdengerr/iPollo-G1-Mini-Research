# All pages

Every page by subject. New here? Read the [overview](overview.md).

## Start here

- [Overview](overview.md)
- [Confirmed findings](reverse-engineering/confirmed-findings.md)
- [Open questions](reverse-engineering/open-questions.md)
- [Knowledge index](knowledge-index.md)
- [Methodology](reverse-engineering/methodology.md)
- [Terminology](appendices/terminology.md)

## Boards and parts

- [Host Board](hardware/host-board.md)
- [Hash Board](hardware/hash-board.md)
- [Connectors and Headers](hardware/connectors-and-headers.md)
- [Bill of Materials](hardware/bill-of-materials.md)
- [Power Delivery](hardware/power-delivery.md)

## The G22 chip

- [G22 package and memory topology](hardware/asic-package-and-memory.md)
- [G1 Mini ASIC architecture: evidence and limits](reverse-engineering/asic-architecture.md)
- [G1 Mini ASIC register atlas](reverse-engineering/asic-register-atlas.md)
- [G22 internal-topology hypotheses](reverse-engineering/internal-topology.md)
- [Experiments to distinguish G22 topology](reverse-engineering/topology-experiments.md)
- [What can the G22 use as a clock?](reverse-engineering/g22-clock-evidence.md)

## Speed, yield and energy

- [G1 Mini operating points: what is measured and what is missing](reverse-engineering/operating-points.md)
- [G22 performance controls: what limits mining and what to test next](reverse-engineering/g22-performance-controls.md)
- [Where the missing 16 % of proofs go](reverse-engineering/graph-normalized-proof-yield.md)
- [Historical local 2100 control window](reverse-engineering/historical-local-2100-control.md)
- [Wall energy window length on the G1 Mini](measurements/wall_windows.md)
- [What the wall meter resolves during short power dips](reverse-engineering/meter-intervals.md)
- [Sampling interval can move the apparent power average](reverse-engineering/meter-spectrum.md)
- [Serial activity near six low meter indications](reverse-engineering/meter-serial-activity.md)
- [Installed G22 reader cadence and energy](reverse-engineering/installed-reader-timing.md)

## Power, standby and fans

- [Stopping compute, regulator access, fans and standby power](hardware/physical-standby.md)
- [Physical standby data](appendices/physical-standby-data.md)
- [Switching off the core and memory rails: what is known and the next test](hardware/regulator-shutdown-proposal.md)
- [Which regulator temperature would a G1 Mini report?](hardware/regulator-stage-temperature.md)
- [Linux supply registrations on one running G1 Mini](measurements/power-domains.md)
- [G1 Mini onboard PWM device identity](measurements/onboard-pwm-binding.md)
- [Legacy bridge ownership on one G1 Mini](measurements/bridge-ownership.md)
- [MCU adapter identity and the two temperature client entries](measurements/adapter-identity.md)
- [Stock DDR reports and host status on one boot](measurements/dual-rail-diagnostic-observation.md)
- [Post-A4 regulator telemetry in a custom MCU fixture](reverse-engineering/post-a4-rail-mailbox.md)
- [Why the existing G22 telemetry mailbox cannot switch off the ISL68127](reverse-engineering/g22-mailbox-destinations.md)
- [Can a host tell whether the enable byte was freshly read?](reverse-engineering/g22-enable-reply.md)

## Protection and temperature

- [G1 Mini protection and recovery boundaries](reverse-engineering/protection-boundaries.md)
- [Which G22 deadlines require a local clock?](reverse-engineering/g22-deadlines.md)
- [G22 sensor updates while both ASIC clocks are held](hardware/g22-held-sampling.md)
- [Fresh decisions can coexist with old UART temperatures](reverse-engineering/reader-temperature-age.md)
- [Reader temperature and fan decision freshness on December 23](reverse-engineering/reader-decision-age.md)
- [Missing temperature during installed-reader operation](reverse-engineering/installed-reader-temperature-gap.md)
- [Installed reader after the December 23 telemetry gap](reverse-engineering/installed-reader-m36.md)

## Native ARM mining

- [Native ARM delivery on the installed tuned G22](hardware/native-arm-delivery.md)

## Custom G22 firmware

In the order of the work, December 4 onward.

- [History of custom mining, December 2026](reverse-engineering/custom-mining-history.md)
- [G22 loader tail comparator](firmware/loader-tail-comparator.md)
- [A4-only custom control retention](reverse-engineering/timer3-control-retention.md)
- [First asynchronous two-work run](reverse-engineering/async-two-work-first-run.md)
- [Asynchronous G22 known-vector proof control](reverse-engineering/async-known-vector-proof.md)
- [First pool-accepted share from the custom G22 pipeline](reverse-engineering/first-custom-pool-accepted-share.md)
- [Bounded custom-mining and flat-progress rescue results](reverse-engineering/sustained-custom-rescue-results.md)
- [One-hour ASIC work and result observation](reverse-engineering/one-hour-asic-work-result.md)
- [Continuing ASIC results after an ACK: first physical screen](reverse-engineering/continuation-after-ack-screen.md)
- [Stock-order clock-control reassertion: bounded screen](reverse-engineering/clock-control-reassertion-screen.md)
- [Half-interval watchdog screen: CMD01 timeout and partial UART capture](reverse-engineering/watchdog-half-interval-timeout.md)
- [Where saved custom proofs were observed and lost](reverse-engineering/custom-proof-delivery-ledger.md)
- [Separating proof age from the latest work dispatch](reverse-engineering/hybrid-proof-age.md)
- [Four-result spacing in the physical hybrid runs](reverse-engineering/hybrid-four-result-spacing.md)
- [What the hybrid miner proved and what the direct pipeline must repeat](reverse-engineering/hybrid-to-direct.md)
- [Offline proof verification and grace-boundary evidence](reverse-engineering/offline-batch-verifier-and-grace.md)

## Pool jobs

- [Same-height jobs and submission replies: what is known](reverse-engineering/same-height-job-replies.md)
- [Can successive job notices sustain a direct session?](reverse-engineering/notice-coverage.md)
- [Accepted work near the proposed renewal request](reverse-engineering/renewal-credit-timing.md)

## Serial link

- [UART Protocol](protocols/uart-protocol.md)
- [Frame Types](protocols/frame-types.md)
- [ACK / NACK Behavior](protocols/ack-nack-behavior.md)
- [Algorithm Select](protocols/algorithm-select.md)
- [When identical host traffic hides a queued result](protocols/queue-lifecycle.md)
- [Can a fixed assignment measure G1 Mini execution speed?](protocols/fixed-work-timing.md)
- [Distinguishing host serial recovery from pool credit](protocols/reader-screen.md)
- [Diagnostic UART voltage records and setup order](protocols/diagnostic-uart-records.md)
- [What a G22 mailbox print proves](protocols/mailbox-request-prints.md)
- [Five-second UART status prediction and a separate 92-second gap](protocols/stock-status-cadence.md)
- [Status gaps, fan demand and regulator observations on one G1 Mini](protocols/stock-status-gaps-and-rail-observations.md)
- [Status continuity under result traffic at 2100 MHz](protocols/status-continuity-under-result-traffic.md)

## Factory software

- [Stock Software Overview](firmware/stock-software-overview.md)
- [Boot and Storage](firmware/boot-and-storage.md)
- [OpenWrt Layout](firmware/openwrt-layout.md)
- [cgminer Integration](firmware/cgminer-integration.md)
- [MCU Firmware](firmware/mcu-firmware.md)

## Cooling-only SD boot

One attended experiment and its detailed notes.

- [Attended OpenWrt SD boot on a G1 Mini](hardware/attended-sd-boot.md)
- [Three distinct G22 requests returned the same four bytes](hardware/sd-cooling/application-length-readback.md)
- [SD fan feedback at the supervisor polling interval](hardware/sd-cooling/cadence.md)
- [What checksum status establishes on the Mini](hardware/sd-cooling/checksum-admission.md)
- [What the controller command counter can establish](hardware/sd-cooling/command-accounting.md)
- [When a repeated controller word can hide a fault](hardware/sd-cooling/command-freshness.md)
- [Three complementary controller reads on the cooling-only SD boot](hardware/sd-cooling/companion.md)
- [First controller response on the cooling-only SD boot](hardware/sd-cooling/controller-response.md)
- [Duplicate response across address regions on the cooling-only SD boot](hardware/sd-cooling/duplicate-response.md)
- [Settled wall power on the fixed-cooling SD boot](hardware/sd-cooling/dwell.md)
- [When timer progress first becomes observable in the original startup](hardware/sd-cooling/early-timer-service.md)
- [Fan readiness before worker startup on the SD host](hardware/sd-cooling/fan-parent-handoff.md)
- [Fan timing on the fixed-cooling SD boot](hardware/sd-cooling/fan-period.md)
- [Alternating timer deadlines on the G1 Mini SD boot](hardware/sd-cooling/fan-phase.md)
- [Fan feedback on the cooling-only SD boot](hardware/sd-cooling/fan-scan-bounds.md)
- [One recurrent readout across seven register fields](hardware/sd-cooling/historical-register-outliers.md)
- [What the hybrid boots establish about Timer0](hardware/sd-cooling/hybrid-timer-progress.md)
- [What changed at the G22 loader reporting address](hardware/sd-cooling/loader-observations.md)
- [Startup receipt expiry during a pending status request](hardware/sd-cooling/receipt-expiry.md)
- [Original startup appeared before the host transferred an image](hardware/sd-cooling/reset-before-transfer.md)
- [G22 restart application and the clock check](hardware/sd-cooling/restart-clock-order.md)
- [Linux adapter selection on the SD boot](hardware/sd-cooling/selection.md)
- [Temperature sources during G22 replacement](hardware/sd-cooling/thermal-availability.md)
- [G22 timer rates across archived clock settings](hardware/sd-cooling/timer-domain.md)
- [What the diagnostic UART can time](hardware/sd-cooling/uart-timing-limits.md)
- [Watchdog ownership on the cooling-only SD boot](hardware/sd-cooling/watchdog-owner.md)

## Records

- [Source Evidence](appendices/source-evidence.md)
- [Pull request map](pull-request-map.md)

Data files sit next to the page that uses them. The register atlas is also available as [CSV](reverse-engineering/asic-register-atlas.csv).

## Moved pages

On December 28, 2026 seven pages moved from the top folder into `docs/`: the two G22 mailbox pages to `reverse-engineering/`, regulator stage temperature to `hardware/`, dual-rail observation to `measurements/`, and three status pages to `protocols/`. The old text of Confirmed findings about custom mining is now [its own history page](reverse-engineering/custom-mining-history.md).
