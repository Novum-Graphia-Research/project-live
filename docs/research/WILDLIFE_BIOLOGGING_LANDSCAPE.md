# Wildlife biologging — cross-disciplinary research notebook

Date: 2026-12-01. Exploratory survey accompanying [portable edge hardware](PORTABLE_EDGE_HARDWARE_LANDSCAPE.md) and [medical telemetry](MEDTECH_TELEMETRY_LANDSCAPE.md). Related: [requirements](../requirements/LEDGER.md) R00/R03/R07/R08/R10/R13/R22/R28, [Surfer OS](../SURFER_OS.md), LIVE-014/019/022.

## Scope and evidence status

Preserve the preceding literature survey before further exploration. The reported results below are transcribed from that survey; original papers and numerical denominators have not been independently rechecked in this documentation pass. These are research leads, not validated Project LIVE results. Animal telemetry and human medical systems have different ethical, physiological and safety constraints. No architecture decision, device access or actuation is authorized.

## Literature and findings

### Software-defined biologging

[From biologging to conservation: Tracking individual performance in changing environments (PNAS, 2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12337290/).

Reported research direction: use deviations from historical physiological or behavioral patterns to adapt sampling, activate additional sensors or request investigation; combine physical sensors into virtual-sensor information. Transfer hypothesis: adaptive acquisition can reduce resource expenditure while preserving relevant evidence. Investigate software-defined biologging, adaptive biologging and Internet of Animals as search terms. Do not equate this conceptual overlap with an implemented Bayesian active-investigation architecture.

### WildFi

[Paper](https://doi.org/10.1111/2041-210X.13798) · [Open hardware and firmware](https://github.com/trichl/WildFiOpenSource).

Reported ESP32 platform approximately 26 × 18 mm and 1.28 g without battery/GPS extension, with motion/environmental sensors and 256 MB storage. Autonomous Wi-Fi transfer, local gateways and interrupted-transfer recovery are particularly relevant.

Earlier survey recorded transfer rates of approximately 230 kB/s to a local gateway, 225 in dense forest, 200 through concrete walls and 20 for direct cloud upload. These are configuration-specific reported measurements, not controlled comparisons of radio hardware. Verify units, conditions and denominators before reuse.

Transfer hypothesis: local acquisition and eventual internet delivery need not share a transport or availability assumption. Inspect firmware, schematics, recovery semantics and licences before adopting anything.

### Progressive sensing in seabirds

Korpela et al. (2020), [Machine learning enables improved runtime and precision for bio-loggers on seabirds](https://doi.org/10.1038/s42003-020-01356-8).

Reported use of accelerometer-based decision trees to trigger energy-intensive camera acquisition on an ATmega328 (2 KB RAM, 32 KB program memory). Earlier survey recorded approximately 15-fold target-video precision improvement relative to periodic sampling and potential tenfold runtime extension relative to continuous video. Verify exact definitions and experimental versus estimated quantities.

Retain negative findings: reported camera startup delay of 2–3 seconds, foraging recall of 56%, precision of 27% in fully labelled gull data, orientation sensitivity and waterproofing failures. These are context-specific, not universal detector performance.

Transfer hypothesis: cheap detectors may justify selective expensive sensing, but missed triggers, startup latency, placement and enclosure failures can bias evidence. Compare simple decision trees against more complex classifiers and continuous/fixed-rate baselines.

### Resource-efficient transmission

[Resource-efficient data transmission for WiFi-capable bio-loggers based on machine learning (PLOS One, July 2026)](https://doi.org/10.1371/journal.pone.0354146).

Earlier survey reported 14.68% energy savings in modeled realistic transmission scenarios using embedded decision trees and WildFi. Verify model assumptions, measured versus modeled energy, and selection effects. The reported training-to-deployment pipeline is a useful replication lead.

Transfer hypothesis: simple embedded classifiers may outperform unnecessary accelerator complexity on total resource cost. Selection for transmission must not silently erase uncertainty or compromise authorized historical investigation.

### Delay-tolerant networking

Sommer et al. (2018), [Delay-Tolerant Networking for Long-Term Animal Tracking](https://doi.org/10.1109/MIC.2018.011581518).

Reported architecture separates mobile devices, opportunistic gateways and centralized processing. A secondary account cited 73 flying foxes and approximately 2,000 km of infrastructure extent; primary-paper verification pending. Treat intermittent connectivity as an operating condition rather than an exceptional fault.

Transfer hypothesis: separate observation time, actual availability and eventual synchronization; preserve original online evidence cutoffs after delayed delivery. Study DTN expiry, duplication, acknowledgements and recovery semantics. Eventual delivery cannot establish real-time availability.

### Instrumentation changes the observed subject

[Animal tag technology keeps coming of age: an engineering perspective (2021)](https://doi.org/10.1098/rstb.2020.0229).

Reported concern: attached instrumentation can alter behavior, energy expenditure and survival, affecting validity of observations. Transfer hypothesis: diabetes sensing, prompts and automation may alter behavior and attention, including successful adaptation that is not visible in telemetry. This is an analogy and research question, not proof of identical mechanisms. Evaluate observation burden alongside information quality; do not infer absence of burden from successful operation.

Additional literature lead: [2026 wildlife machine-learning review](https://doi.org/10.7717/peerj.21069).

## Candidate comparative experiments

- Compare fixed-rate, cheap-detector-triggered and progressively escalated acquisition on identical synthetic/replay workloads. Record missed events, false candidates, startup latency, predictive quality, energy and compute costs.
- Compare simple decision trees, CPU inference and optional NPU inference at matched quality and workload; include memory, end-to-end energy and latency rather than isolated kernel speed.
- Exercise interrupted uploads, duplicate delivery, expiry and delayed evidence with immutable online snapshots. Report timely availability separately from eventual completeness.
- Measure selection bias and missingness; no observation is not evidence of no event. Preserve authorized provenance and retention constraints.
- Investigate instrumentation burden, placement and mechanical failure as contributors to observation quality. Human attention, consent and agency remain explicit requirements.

## Next discovery leads

Specialist biologging engineering blogs, forums, manufacturer field reports, International Bio-Logging Society, Movebank and animal telemetry issue trackers remain unsurveyed. Radio astronomy is a proposed subsequent domain: transient detection, hierarchical acquisition, buffered retrospective investigation, distributed timing and weak-signal uncertainty. No findings from that domain are asserted here.

## Validation and decisions

Documentation only. No code, dependencies, permissions, contracts or treatment boundaries changed. No source tests, hardware tests, external-link audit or local git diff check run in this connector pass. Original paper verification and maintainer review remain open. No merge requested.
