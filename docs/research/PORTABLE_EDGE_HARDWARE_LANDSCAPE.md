# Portable edge hardware landscape — research notebook

Date: 2026-12-01. Status: exploratory literature and developer-source review; not a hardware selection or accepted ADR.

Related: [ADR 0005](../decisions/0005-nordic-thingy91x-hardware-target.md), [WP1](../../wp1-deterministic-mmu-bridge/README.md), [requirements](../requirements/LEDGER.md) R00/R01/R03/R07/R09/R12/R14, LIVE-014, and [Surfer OS](../SURFER_OS.md).

## Purpose and scope

Investigate transferable engineering experience from industrial IoT, mobile gateways, wearables and medical telemetry. The relevant problems (radio availability, power, timing, recovery, observability and low-attention interaction) are not specific to diabetes. Keep Thingy:91 X as the comparison baseline; do not infer maturity from newer silicon or a commercial enclosure. All research remains non-actuating, with independent treatment. No device access, procurement, architecture change or clinical claim is authorized here.

## Evidence status

This notebook consolidates earlier exploratory web research. Links are retained for reproducibility and follow-up; they have not all been reopened in this documentation pass. Manufacturer specifications are claims about components, forum reports are configuration-specific, and independent benchmarks are bounded experiments. No hardware measurements or independent assurance review were performed for this note. Recheck exact revisions, availability, licences and quoted values before relying on them.

## Thingy:91 X: findings worth retaining

- Nordic nRF5340 application/network cores, nRF9151 cellular application processor, nRF7002 Wi-Fi and nPM1300 power management form a useful heterogeneous baseline. See the existing ADR for exact board and SDK details.
- [BLE/Wi-Fi coexistence discussion](https://devzone.nordicsemi.com/f/nordic-q-a/121148/ble-wi-fi-co-existence-on-thingy-91-x): Nordic support reportedly identifies nRF5340 hosting of Wi-Fi as relevant to automatic antenna arbitration. Verify against pinned SDK and schematic.
- [Coexistence build discussion](https://devzone.nordicsemi.com/f/nordic-q-a/117848/enable-coexistence-between-wi-fi-ble-on-thingy91x): reported RAM overflow in an earlier sample configuration; not a measured limit of current WP1.
- [Quiescent current discussion](https://devzone.nordicsemi.com/f/nordic-q-a/118884/quiescent-current---thingy-91x-vs-thingy-91-with-ble-enabled): reported approximately 100 µA with BLE enabled on 91 X versus 30 µA on original 91, and 25 µA with BLE disabled. Shared RF switch and power-up timing are relevant. These are stock bridge sleep measurements, not continuous monitoring.
- [BLE performance discussion](https://devzone.nordicsemi.com/f/nordic-q-a/122026/thingy-91x-vs-thingy-91-ble-performance/538074): reported approximately 0.8 dB RF loss relative to original 91, including switch contribution. Not a body-worn link-budget measurement.
- [Nordic/Memfault field debugging](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/behind-the-scenes-of-debugging-the-thingy-91-x-for-launch-with-memfault): reboot, modem and heap failure investigations illustrate the value of field diagnostics.
- [Independent BLE PAwR to LTE gateway](https://www.t4as.org/me/projects/thingy91x/): promising source of multi-processor IPC, persistence, boot checks and update/recovery experience. Inspect linked code and licence before reuse.
- [Jeremy Cook power experiments](https://www.hackster.io/JeremyCook/nordic-thingy-91-x-first-flash-and-power-testing-2e0ffa), [Golioth Zephyr integration](https://blog.golioth.io/nordics-new-thingy91-x-already-work-on-golioth/), [GPIO experiments](https://www.hackster.io/r-scott-coppersmith/basic-gpio-on-the-nordic-thingy-91-x-90392e): useful practical starting points, not workload qualification.

## Alternatives and maturity

| Candidate | Why retain | Limitation / open question |
| --- | --- | --- |
| Original Thingy:91 | Simpler BLE/cellular comparison without Wi-Fi | Older platform; lifecycle |
| Minew MG5 | Commercial mobile BLE/cellular gateway | Firmware ownership and electrical documentation unverified |
| Fanstel SL40F6 / BLG840FB4 | Industrial and medical telemetry gateway references | Exact variant, portability, firmware access and availability |
| Ezurio Sentrius MG100 | Historical industrial gateway design | Reported lifecycle/last-time-buy concern; confirm before sourcing |
| Apricity / Nordic LTE gateway | [Public firmware and known limitations](https://github.com/nRFCloud/lte-gateway) | Historical reference, not a current recommendation |
| SensWear | [Open wearable sensing project](https://www.crowdsupply.com/sensera-technologies/senswear-wearable-dev-kit) | No standalone cellular path; availability uncertain |
| SafeX | [Industrial tactile/wearable interface examples](https://www.bleenc.io/devices/) | Firmware replaceability and independent cellular not established |

OEM/ODM leads: [Fanstel](https://www.fanstel.com/), [Minew](https://www.minew.com/iot-gateway/), [Ezurio](https://www.ezurio.com/). No supplier contact or quotation has been obtained.

## Fanstel modular platform and newer Nordic silicon

Sources to retain:
- [August 2026 catalogue mirror](https://device.report/m/ceaac30c1ae0210c93cf516bb3d0844d561f74625bf420b98fdd1e906deabe95.pdf) (earlier review used indexed extracts; full PDF access incomplete).
- [September engineering specification mirror](https://manuals.plus/m/104ec4c9845bb89b9d5c3d8a1a29c84ba92ba4af98c90bbf3433878319cfbe34) (reported draft 0.90; confirm current revision with vendor).
- [Fanstel engineering downloads](https://www.fanstel.com/download-opensource).
- [Nordic LM20B reference layout](https://www.nordicsemi.com/Products/nRF54LM20B/Reference-layout).

Candidate M.2 variants identified in exploratory research: LB51E20BC (BLE/cellular), LB51E20BC02C (adds Wi-Fi), LB51E20BNE and LB51E20BXE (amplified RF variants), LB51EH20C02C (H20-based variant). Confirm exact suffixes, pinout compatibility, antenna topology, firmware support, sample availability and certifications before selection. LBG20BC02C is an enclosed gateway candidate, reportedly 107 × 141 × 40 mm including bracket; useful as bench hardware rather than an assumed pocket device.

The LM20B combines Cortex-M33, RISC-V coprocessor and Axon NPU. Potentially useful for cheap local evidence classifiers, not a reason to migrate deterministic supervision. Higher transmit power does not establish improved reception or coexistence. The nRF5340 dedicated network-core architecture is a meaningful baseline. Newer silicon and draft module documentation do not establish greater maturity.

### Independent and industry coverage

- [CNX Software: LM20B and Axon NPU](https://www.cnx-software.com/2026/01/07/nordic-semi-nrf54lm20b-wireless-soc-integrates-128-mhz-axon-npu-for-edge-ai-workloads/).
- [Hackster: Axon NPU benchmark on Zephyr](https://www.hackster.io/maxxlife/nrf54lm20-axon-npu-benchmark-on-zephyr-9c1998): earlier review recorded 395,748 CPU cycles versus 16,110 NPU cycles for a specific dense-layer workload (~24.6x ratio). Reproduce on pinned hardware/toolchain; not an energy, end-to-end latency or physiological inference benchmark.
- [Nordic engineering blog: Meet the Axon NPU](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/meet-the-axon-npu).
- Further search venues: [DevZone](https://devzone.nordicsemi.com/), [Zephyr discussions](https://github.com/zephyrproject-rtos/zephyr/discussions), [Interrupt](https://interrupt.memfault.com/), [Embedded Computing Design](https://embeddedcomputing.com/), [EEVblog](https://www.eevblog.com/forum/), [r/embedded](https://www.reddit.com/r/embedded/). These are discovery leads, not evidence of specific implementations.

## Comparative research questions

Compare unchanged Thingy baseline, simpler BLE/cellular platform, modular OEM carrier and custom carrier only if justified. Record exact hardware revision, SDK, configuration, workload and raw measurement provenance. Evaluate concurrent synthetic sensor traffic, latency distributions and gaps, RF coexistence, recovery and reset propagation, shared power dependencies, memory headroom, battery endurance, tactile accessibility, update rollback and documentation/lifecycle. Test on isolated bench fixtures; do not connect research output to treatment. A separate supervisor is an exploratory alternative, not a feature of Fanstel modules or an approved architecture.

## Next literature round: MedTech and adjacent communities

Search open medical telemetry, remote patient monitoring gateways, ambulatory wearables, open-source diabetes research (Loop, Nightscout, OpenAPS, AndroidAPS), interoperability communities (IEEE 11073, HL7/FHIR device data), human factors and medical-device reliability. Include engineering blogs, issue trackers, conference proceedings, IEEE EMBC, ACM IMWUT, Journal of Diabetes Science and Technology, Diabetes Technology & Therapeutics, and industry publications such as Medical Design & Outsourcing and Medical Device Network. These are proposed search venues, not reviewed findings.

Prioritize transferable evidence about body-area radio links, missing data, clock/availability semantics, independent monitoring, fault recovery, usability, attention and field failures. Record negative findings and distinguish clinical evidence from component claims. Avoid collecting personal health records or operational pump-control instructions. No clinical or regulatory equivalence is inferred from industrial or radio certification.

## Decision and validation record

No new decision. No code, dependencies, permissions, contracts or treatment boundaries changed. No source tests, hardware tests, external-link audit or local git diff check run in this documentation-only connector pass. Maintainer review and source re-verification remain open.
