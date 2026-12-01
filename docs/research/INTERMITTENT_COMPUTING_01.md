# Intermittent computing I — persistence, time and recovery

2026-12-01. Follow-up to [wildlife instrumentation III](WILDLIFE_BIOLOGGING_03.md). Related [ADR 0005](../decisions/0005-nordic-thingy91x-hardware-target.md), R07/R10/R12/R22/R28, LIVE-014/019/022. Publisher abstracts and repository excerpts reviewed; full papers, implementations and benchmarks not independently audited.

## Sources and observations

- Colin and Lucia, [Chain (2016)](https://doi.org/10.1145/3022671.2983995): restartable tasks communicate through separated channels. Authors report 2–7x throughput versus their contemporary comparator across four applications. Transfer: explicit commit boundaries for observation processing; no guarantee of external-effect atomicity.
- Maeng et al., [Alpaca (2017)](https://doi.org/10.1145/3133920): privatized shared updates atomically committed at task end; authors report up to 15x performance and 5.5x memory improvement against prior systems. Maxima, not current Zephyr benchmarks.
- Kortbeek et al., [TICS (2020)](https://doi.org/10.1145/3373376.3378476): time-aware checkpointing and expiration abstractions for legacy embedded code. Transfer: computational recovery does not establish evidence freshness.
- Hester et al., [Persistent clocks (2016)](https://doi.org/10.1145/2903140): capacitor/SRAM decay estimates elapsed unpowered time, reported accurate through interruptions up to 45 seconds. Investigate uncertainty and limitations, not a replacement for validated RTC.
- [ICEr (2021)](https://doi.org/10.3390/electronics10080879): energy-aware backup and restore, reported up to 50% reduction in relative execution-time overhead and 49.5% energy overhead versus Hibernus under tested conditions.
- [Intermittent computing survey (2021)](https://doi.org/10.1016/j.sysarc.2020.101859): circuits, runtimes, consistency, debugging and quality/energy tradeoffs; useful citation-traversal starting point.
- Srisinsuphya et al., [Stateless optical RISC-V platform (June 2026)](https://doi.org/10.1587/elex.23.23.20260174): reported over 300 cold starts with no bit errors observed in ID transmission, mean operating window 1.17 s across 37 cycles, charging 50–697 s. Simple known-state restart is an alternative to checkpointing when workload permits; not reliability evidence for complex telemetry.

## Transfer hypotheses and negative cases

Separate durable computational state, real-world observation validity, elapsed time and external side effects. An interrupted transmission may have reached its destination before local acknowledgement persisted; test retry/idempotence with synthetic endpoints. A recovered snapshot can be internally consistent yet stale. Preserve actual availability and original evidence cutoffs. Clock uncertainty or missing observations remain explicit. Compare clean restart, journal/replay and task checkpoint approaches; measure energy, wear, latency, duplicate effects and recovery under injected faults. No changes to existing WP1 interlocks or treatment independence.

## Further discovery

Follow Chain/Alpaca citations into InK, Mayfly, DINO, peripheral consistency and intermittent debugging; investigate runtime repositories, ENSsys and embedded engineering blogs and FRAM hardware field experience. This round concentrated on academic abstracts, not independent developer forums. No code, architecture, permissions or treatment changes. No tests, local diff check or full link audit run. Maintainer review pending.
