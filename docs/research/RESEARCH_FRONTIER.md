# Research frontier — deferred branches
2026-12-02. Living research ledger, not a roadmap or implementation commitment. Retrospective seed from research discussions and PRs #21/#22; completeness and source verification remain open.

## Operating convention
After each research pass: record findings, negative results, provenance and uncertainties in PR #21; extend PR #22 (The Invisible Adaptor) only when findings materially inform empirical human learning/co-adaptation; record every identifiable deferred research branch in this PR except the immediate next proposed pass. That next pass is tracked in the research discussion/current notebook instead. Record leads before moving on; deduplicate by stable ID while preserving provenance. When explored, mark status and link results rather than erase. A branch is a research question, not an instruction to implement. No personal data or private correspondence. No merge without maintainer decision.

## Frontier seed
ID | Domain / question | Starting point | Status
---|---|---|---
F01 | Industrial portable gateways, mature alternatives and lifecycle | PR21 hardware landscape; Fanstel, Minew, Ezurio, Apricity | deferred
F02 | Fanstel nRF54LM20B modules, Axon workload energy, SDK maturity | PR21 hardware landscape | deferred
F03 | Nordic coexistence, shared antennas, PAwR and multi-radio field failures | PR21 hardware landscape; t4as.org/me/projects/thingy91x/ | deferred
F04 | Headset-only voice interfaces, LE Audio and cellular IP constraints | Nordic nRF5340/nRF9151; prior discussion | deferred
F05 | RADAR-IoT/RADAR-base and medical telemetry interoperability | PR21 medtech telemetry; PMC11280905 | deferred
F06 | Wireless coexistence testing and functional performance | FDA CDRH coexistence tool; ANSI C63.27/AAMI TIR69 | deferred
F07 | Open wearable hardware maturity and sustainability | EmotiBit, Biocoin, OpenBCI, SensWear | deferred
F08 | Wildlife opportunistic networks and delay-tolerant telemetry | WildFi, flying fox DTN | deferred
F09 | Adaptive sampling bias, informative missingness and selection | Wildlife rounds II/III; PMC11116194 | deferred
F10 | Clock synchronization, uncertainty and historical evidence cutoffs | Wildlife II; DOI 10.1038/s42003-026-09949-5 | deferred
F11 | AudioMoth/A3EM firmware, independent field reports, Ambiq errata | Wildlife II/III | deferred
F12 | Energy harvesting, autonomous peripherals and per-operation energy observability | Wildlife III; Bäumker et al. | deferred
F13 | Removable auxiliary sensors and experimental independence | SensorDrop PMC10318577 | deferred
F14 | Space delay-tolerant networking and distributed scientific instruments | Medtech landscape follow-up | deferred
F15 | Mining, firefighter and industrial lone-worker communications | Medtech landscape follow-up | deferred
F16 | Railway safety, signaling, hearing aids and accessibility systems | Medtech landscape follow-up | deferred
F17 | Mayfly, InK, DINO and formal intermittent input semantics | Intermittent computing I/II | deferred
F18 | Shepherd energy-trace replay, DIPS+ replication and instrumentation effects | Intermittent II | deferred
F19 | Modern FRAM/MRAM field reliability, persistence energy and wear | Automotive I, vendor notes and independent reports | deferred
F20 | Automotive power integrity, transient testing and low-power supervisory ICs | Automotive I/II | deferred
F21 | Zephyr storage regression applicability to pinned NCS and recovery loops | Automotive I/II, issues 103029/126961/80835 | deferred
F22 | Common-cause failures, redundancy switching and semantic interface errors | NASA JPL lessons 799/2041 | deferred
F23 | STPA-Coordination, dynamic STPA, CAST and independent analyst agreement | Systems-theoretic safety I | deferred
F24 | STPA standards and medical-device assurance mapping; regulatory evidence limits | SAE J3187/J3307, ISO14971, IEC62304 leads | deferred
F25 | Human factors: distributed cognition, situated action, invisible articulation work | Suchman; Star & Strauss; Bainbridge | deferred
F26 | Organizational learning, institutional self-image and compositional accountability | CAST, safety science, organizational research | deferred
F27 | Survey construct development, original dt-report instruments and translation | PR22 | deferred
F28 | Longitudinal measures, psychometrics, selection and causal estimands | PR22 | deferred
F29 | Offline knowledge-transfer tasks, practice effects, calibrated confidence | PR22 learning framework | deferred
F30 | Patient-led research governance, funding eligibility and independent review | PR22 | deferred
F31 | Physiological context inference, marginal evidence value and EVSI calibration | LIVE architecture and WP2 | deferred
F32 | Privacy-preserving edge sensing, correlation and provenance | LIVE WP3 | deferred
F33 | Human attention budgets, interaction timing and accessibility | LIVE WP2/WP4 | deferred
F34 | Human–AI conversational repair, hidden compensation and measurement | IT Butler conceptual research; no private data | deferred
F35 | Organizational success as changing incentives and research independence | Research governance; candidate literature on motivated reasoning and group dynamics | deferred

The immediate next proposed pass (deeper original artificial-pancreas STPA work and associated human adaptation literature) is intentionally excluded as an active expedition; capture its unselected offshoots afterward. FRAM functional resonance / Safety-II is a separate deferred lead (F36), not ferroelectric RAM: Hollnagel's work-as-done, everyday variability and resilience engineering.

## Naming
The Invisible Adaptor is the working title of PR22. Preliminary web search finds descriptive uses of both invisible adapter/adaptor in optical perception research and lighting hardware; no legal clearance or exclusivity claimed. Product naming remains undecided. 
