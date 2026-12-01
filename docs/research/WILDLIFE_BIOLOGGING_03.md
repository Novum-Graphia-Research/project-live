# Wildlife biologging III — autonomous instrumentation and power

2026-12-01. Follow-up to [round II](WILDLIFE_BIOLOGGING_02.md), related R00/R03/R08/R10/R13/R22/R28 and LIVE-014/019/022. Web source excerpts reviewed this round; no replication or source-code audit.

## A3EM: whole-system energy and evidence quality

[Project engineering record](https://a3em.com/research.html), [2025 system paper](https://www.mdpi.com/2224-2708/14/4/66), [WILDLABS account](https://wildlabs.net/en/article/listening-animals-perspective). Authors report storage writes dominated power; batching audio/log/IMU writes reduces SD wakeups. Reported currents: earlier continuous recording 7.878 mA; optimized 8 kHz audio + 50 Hz IMU 2.08 mA; 16 kHz audio + IMU 2.13 mA; low-power listening approximately 1.5 mA; deep sleep/magnet wait approximately 0.3 mA versus earlier approximately 0.5 mA. These configurations differ, not a controlled MCU benchmark. Planning model estimates about 158 days with 7000 mAh battery; storage becomes limiting. Transfer: profile complete workloads and peripheral wakeups before optimizing inference.

Cold-weather field deployments on sheep/caribou reportedly exposed analog front-end artifacts below roughly 5–10 C. Digital PDM microphone substitution eliminated reported artifact in freezer testing. Transfer: valid-looking data may be degraded despite apparently healthy acquisition; evaluate environmental conditions and independent reference measurements. No medical equivalence implied.

Project reports compressed classifier and adaptive-filter experiments, including simulated rare-event retention; elephant rumble filter manual validation approximately 98–99% precision and 75–85% recall. Distinguish simulation and bounded validation from generalization. As recording power fell, authors increasingly emphasized classification for later filtering/annotation rather than in-field energy savings. Reassess selective acquisition when resource economics change.

## Ambiq and firmware

[Ambiq Apollo4 documentation](https://contentportal.ambiq.com/en/apollo4) lists errata and known SDK defects; inspect exact silicon and SDK revisions. [A3EM firmware](https://github.com/vu-a3em/a3em-firmware) README separates board revisions, peripheral wrappers and application. README says Apollo4 Pro, while project/paper describe Plus; resolve discrepancy before hardware selection. Paper describes bare-metal interrupt-driven operation, DMA and memory/power-domain shutdown. Candidate architectural lesson: minimize main-core active time and isolate replaceable peripherals. Not an approved platform substitution; code/licence not audited.

## Energy-autonomous instruments

[Bäumker et al., thermal energy harvesting tracker (2021)](https://www.mdpi.com/1996-1073/14/19/6363): reported GPS fully power disconnected rather than using sleep drawing about 100 µA; ADXL362 motion wake, FRAM storage, capacitor voltage recorded at beginning/end of wake events. Transfer: compare power gating with sleep including restoration costs; log energy alongside evidence. [Earlier batteryless beacon paper](https://doi.org/10.1088/1742-6596/1052/1/012005) reports 25 s beacon interval in tested configuration; no implication for continuous BLE or medical workload.

[Multi-species Sigfox evaluation (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11116194/): authors report 312 devices, 30 species, 12 countries and 177742 messages. Solar, battery and kinetic harvesting variants with energy-dependent transmission. Transfer: availability may be correlated with subject activity and energy supply; explicitly model missingness rather than treating observed samples as representative. Proprietary network is not proposed as dependency.

## Follow-up and validation

Compare whole-system energy at matched observation quality, wake latency, batched storage crash recovery, power-gating restoration costs and environmental signal degradation. Investigate WILDLABS field reports and Ambiq independent developer experience further. Documentation only; no code, architecture, permissions or treatment changes. No local diff check, tests or full link audit; maintainer review pending.
