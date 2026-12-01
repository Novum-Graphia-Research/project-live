# Wildlife biologging II — adaptive observation, buffering and subject burden

Date: 2026-12-01. Follow-up to [first survey](WILDLIFE_BIOLOGGING_LANDSCAPE.md). Related R00/R03/R08/R10/R13/R22/R28, LIVE-019/022. Sources inspected through web excerpts in this round; full-paper review and replication remain pending. No new architecture decision.

## AudioMoth: field distribution shift
[Hill et al., AudioMoth evaluation](https://doi.org/10.1111/2041-210X.12955), first published 2017. Cicada detector laboratory true-positive rate 0.98 and false-positive rate 0.01. Field deployment of 87 devices over five months recorded 129 hours of triggered audio, identified as false positives (wind, birds, dog whistles); hypothetical 12-hour/day continuous acquisition would yield 156,600 hours. Derived reduction 99.9176%. Resource efficiency does not establish detection quality; field recall cannot be inferred. Compare held-out environments, audit non-trigger windows using authorized fixtures, report false negatives separately.

## Concurrent low-power acquisition
[Deploying Acoustic Detection Algorithms (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6387379/). AudioMoth uses 48 MHz Cortex-M4F, 256 KB flash, external 256 KB SRAM, DMA and circular partitions to overlap microphone acquisition with analysis/storage. Transfer hypothesis: bounded authorized pre-event buffers may support retrospective investigation; this is not a claim that AudioMoth implements LIVE's historical semantics. Evaluate overwrite, expiry, trigger delay, consent, deletion, provenance and evidence availability. No raw audio retention is authorized by this note.

## Community field engineering
[WILDLABS: Listening from the Animal's Perspective, 8 Oct 2026](https://wildlabs.net/en/article/listening-animals-perspective). Vanderbilt/Colorado State A3EM authors describe field-tested research hardware being turned into an open toolkit, Ambiq Apollo4, audio plus inertial data, SD card, magnet activation, configurable continuous/scheduled/interval/threshold acquisition and 8–48 kHz audio. Author account, not independent validation; investigate published designs and licences. Transfer: configuration-driven observation and low-friction physical interaction. WILDLABS is a specialist community worth recursive exploration.

## Adaptive scheduling and its cost
[Temporally adaptive acoustic sampling](https://pmc.ncbi.nlm.nih.gov/articles/PMC6787958/): daily schedule optimization using previous observations and forecast covariates across prioritized species/sites. Transfer: compare slower historical policy updates against immediate event triggers; preserve frozen online evaluation windows.
[Cobb and Markham, Adaptive sampling of lion accelerometer data](https://adamcobb.github.io/documents/Cobb2016_lion_acc.pdf): abstract reports reinforcement-learning sampling with 73% battery-consumption reduction and 51% reconstruction accuracy. Verify definitions and experimental/model assumptions before comparison. Negative lesson: energy gain may hide substantial information loss; reconstructed data is not observed data.

## Time provenance
[Automated acoustic identification and localization at scale (2026)](https://doi.org/10.1038/s42003-026-09949-5): GPS NMEA/PPS and sample-offset metadata permit retrospective clock and sample-rate correction. Transfer: retain raw clock evidence and version corrected timestamps; do not retroactively change actual availability or original forecasts.
[WildFi primary paper](https://doi.org/10.1111/2041-210x.13798): specifies temperature-compensated RTC maximum drift 1.5 ppm at 0–50 C, 10 ms timestamp resolution, modular layers and independently operating ESP32 ULP coprocessor. Resolution is not accuracy; evaluate full clock chain. These details extend rather than supersede the first survey.

## Modularity and burden
[SensorDrop (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10318577/): eight deployed units detached auxiliary exhausted sensor bundles after 2–3 weeks while main wild-dog GPS collars remained in place for long-term monitoring. Transfer analogy: optional instrumentation should be removable without disrupting established independent functions; evaluate graceful loss and burden, not literal detachment mechanism. Animal and human ethical circumstances differ.

## Next questions and limits
Study WILDLABS community failures, Ambiq low-power architecture, AudioMoth firmware and licensing, adaptive sampling bias, clock correction and opportunistic networks. Compare simple detectors with NPU approaches at equal detection quality. All experiments proposed only; no code, architecture, permissions or treatment changes. No tests, local diff check or full link audit run. Maintainer review pending.
