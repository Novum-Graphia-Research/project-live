# Medical telemetry and ambulatory sensing — research notebook

Date: 2026-12-01. Exploratory literature record accompanying [portable edge hardware research](PORTABLE_EDGE_HARDWARE_LANDSCAPE.md). Related: [ADR 0005](../decisions/0005-nordic-thingy91x-hardware-target.md), LIVE-014, R00/R01/R07/R08/R09/R10/R12/R13/R22/R28.

## Evidence status and scope

This preserves findings from the preceding literature survey, not a systematic review. Source links and reported findings are retained for subsequent verification; full texts and links were not independently rechecked in this documentation pass. Distinguish published experiments, vendor reports, developer accounts and our engineering interpretations. No clinical equivalence, hardware qualification, new architecture decision or treatment access is implied.

## Published research and transferable methods

| Source | Reported contribution | Project LIVE interpretation and limits |
| --- | --- | --- |
| [Device- and Analytics-Agnostic Infrastructure for Continuous Inpatient Monitoring (2020)](https://doi.org/10.1159/000509279) | Distributed BLE gateways, device hub, storage and independent analytics; gateway selection and buffering | Study observation continuity independent of personal device or analytics provider. Hospital pilot does not establish ambulatory or clinical suitability. |
| [Mitigation of Data Packet Loss in Bluetooth Low Energy-Based Wearable Healthcare Ecosystem (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8533907/) | Reported under 1% packet loss after transmission optimization and zero remaining loss in tested queue-recovery experiments | Historical completeness differs from timely availability. Recovery requires transmitter cooperation; do not assume commercial CGMs provide equivalent access. Verify workload and denominator before comparing. |
| [Performance Assessment for the Validation of Wireless Communication Engines in an Innovative Wearable Monitoring Platform (2024)](https://doi.org/10.3390/s24092782) | Nordic-based concurrent physiological acquisition, synchronization and connection-interval experiments | Reuse experimental methodology, not reported performance as a CGM benchmark. |
| [RADAR-IoT (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11280905/) | Open gateway framework combining wearable and environmental observations with edge processing | Priority follow-up: inspect contracts, deployment experience, permissions and missingness in [RADAR-base](https://radar-base.org/). No claim of equivalent Bayesian active investigation. |
| [FDA/NIST wireless coexistence case study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8886500/) | Functional wireless performance evaluation using Nordic development hardware | Measure the delivered observation function, not merely RSSI or throughput. |
| [FDA regulatory science tool: estimating likelihood of wireless coexistence](https://cdrh-rst.fda.gov/method-estimating-likelihood-wireless-coexistence) | Combines controlled coexistence tests and environmental RF measurements | Candidate statistical methodology; inspect assumptions and applicability before adopting. |

ANSI C63.27, AAMI TIR69 and ISO 14971 are relevant standards leads, not a claim of compliance or a substitute for obtaining current editions.

### Candidate evaluation measures

Record event time separately from actual availability, preserving original evidence cutoffs even after backfill. Compare timely observation availability, distribution and maximum duration of gaps, time to usable fresh evidence after recovery, duplicate and out-of-order observations, synchronization error, and availability during concurrent workloads. Record hardware/SDK revisions, interference configuration, body placement, workload, denominator and uncertainty. Use isolated synthetic fixtures; no real pump commands. These are proposed research measures, not accepted thresholds.

## Open hardware and research communities

- [EmotiBit](https://www.emotibit.com/) and [2024 validation study](https://doi.org/10.1016/j.measen.2024.101075): open physiological sensing and comparison with research instrumentation.
- [Biocoin (2026)](https://doi.org/10.1038/s44328-026-00103-z): reconfigurable biochemical sensing hardware; verify exact board and channel claims before reuse.
- [OpenBCI developer documentation](https://docs.openbci.com/ForDevelopers/ForDevelopersLanding/): raw biosignal acquisition, firmware and community experience.
- [SensWear](https://sens-wear.com/): modular wearable sensing and Zephyr ecosystem; availability and integration remain open.
- [Building and Sustaining Open-Source Medical Device Projects (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12684831/): community sustainability, reproducibility, maintenance and licensing research lead.

## Developer and industry experience

- [NTNU/Nordic Bluetooth Mesh cellular bridge, November 2026](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/diy-gateway-bluetooth-mesh-to-nrf-cloud-via-cellular-bridge-demo): reported nRF54L15/nRF9151 UART integration; inspect linked code and licence. Mesh is not equivalent to CGM BLE traffic.
- [Droid Technologies medical smartwatch case study](https://droid-technologies.com/da/usecases/medical-smartwatch-for-remote-patient-monitoring): vendor account of cellular wearable engineering.
- [Isansys engineering retrospective](https://fidelisuwem.com/projects/isansys/): developer account of concurrent BLE clinical gateway connections; independent replication not established.
- [Keysight wireless coexistence engineering blog](https://www.keysight.com/blogs/en/inds/wireless-coexistence-testing-medical-device-behavior): application-level RF performance metrics.
- [Element wireless medical-device compliance whitepaper](https://www.element.com/resources/white-papers/wireless-medical-device-compliance-whitepaper): body-worn RF and module versus system approvals.
- [OpenAPS troubleshooting archive](https://openaps.readthedocs.io/en/dev/docs/Troubleshooting/CGM-rig-communications-troubleshooting.html): historical connectivity and stale-data experience; extract general failure lessons, not operational dosing instructions.
- [Open Wearables](https://github.com/the-momentum/open-wearables): integration of wearable data providers; inspect data availability semantics and licensing.

## Beyond the obvious domains: next discovery hypotheses

Search by failure mechanism and function rather than product category. Candidate fields (not yet surveyed): wildlife biologging and animal telemetry (battery and intermittent contact); underground mining and firefighter personnel tracking (body attenuation and mobility); spacecraft delay-tolerant networking (availability versus eventual delivery); industrial functional safety and railway telemetry (fault containment and independent supervision); hearing aids and assistive communication (low-attention interaction); ecological sensor networks (missingness, calibration and unattended recovery); distributed scientific instrumentation (clock provenance and reproducibility).

For each lead, retain exact source, date/version, observed result, limitations, transfer hypothesis, falsification test and licensing constraints. Seek negative results, issue trackers, field reports, abandoned prototypes and independent replication alongside papers and vendor documentation. Do not equate analogous engineering problems with equivalent safety requirements.

## Validation and decisions

Documentation only. No source-code audit, hardware test, external-link audit or local git diff check performed in this connector pass. No dependencies, permissions, contracts, architecture or treatment boundaries changed. Maintainer review and source verification remain open.
