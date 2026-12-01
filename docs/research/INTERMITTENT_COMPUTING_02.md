# Intermittent computing II — fault injection and assurance

2026-12-01. Follow-up to [round I](INTERMITTENT_COMPUTING_01.md). Related ADR 0005, R07/R10/R12/R22/R28, LIVE-014/019/022. Publisher abstracts, selected paper sections and repository README inspected; no replication or complete source audit.

## DIPS and DIPS+

[de Winkel et al., DIPS (SenSys 2022)](https://doi.org/10.1145/3560905.3568543); [open hardware/software repository](https://github.com/TUDSSL/DIPS); [reproducibility artifact](https://doi.org/10.5281/zenodo.7938463). GDB-based hardware debugger coupled to programmable power emulator, automatic reconnection and memory/peripheral checks. Supports synthetic waveforms and energy trace replay. Paper documents how software debug instrumentation can mask intermittent bugs through extra checkpoints or altered optimization. Emulator simplifications and debugger intervention limit equivalence to field conditions. Transfer: candidate repeatable bench fault-injection method; verify current board compatibility and licence before reuse.

[Testing Intermittent Battery-free Systems (TU Delft thesis, 2023)](https://repository.tudelft.nl/record/uuid%3Afac79fc2-1000-48a1-8d1e-6aeb71bcd547). DIPS+ supports ARM/MSP430; abstract reports 11x faster reconnection and selected instrumented benchmarks up to 110x slower than uninstrumented versions. Reproducibility shortcomings and runtime overhead challenge task-based approaches. Not a direct refutation of every earlier paper; compare identical workloads, hardware and baselines before conclusions. Inspect thesis and artifact.

## Peripheral recovery

[Branco et al., KARMA (2019)](https://doi.org/10.1145/3356250.3360033): combines peripheral roll-forward and computational rollback at rendezvous points; authors report 83% throughput improvement across three prototype applications versus prior work. Transfer: independently resetting radio/peripheral state cannot be inferred from recovered CPU state.

[RESTOP (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5795800/): SPI/I2C configuration transaction recording and restoration tested on three peripherals; up to 15% configuration overhead and 0.82% overall overhead in tested application. Compare explicit reinitialization with replay. Configuration restoration does not establish external effects or remote device state.

## Formal input validity

[Surbatovich, Lucia and Jia, Towards a formal foundation of intermittent computing (2020)](https://doi.org/10.1145/3428231): formalizes memory/input consistency, repeated input operations, correctness invariants and runtime restoration. Repeated sensor reads can return new values across restarts. [Surbatovich et al., Automatically Enforcing Fresh and Consistent Inputs in Intermittent Systems (2021)](https://doi.org/10.1145/3453483.3454081): distinguishes freshness at use from temporal consistency across multiple inputs. Transfer: evaluate both individual evidence age and coherence of evidence sets, preserving actual availability and original cutoffs. Formal correctness relative to modeled assumptions is not clinical correctness.

## Candidate assurance evidence

For isolated synthetic benches, compare clean restart and recovery strategies; reproduce power traces, reset ordering, interrupted commits and peripheral state mismatch. Retain hardware/firmware revisions, trace identifiers, test oracle, actual output and failure artifacts. Compare instrumented and release builds; validate the test fixture itself. Include stale inputs, temporally incoherent input sets, repeated reads and ambiguous external acknowledgements. No real pump connections or authority changes. These are exploratory tests, not accepted requirements or regulatory compliance evidence.

## Limitations and next pass

Sources are academic papers, thesis and developer repository; independent industry blogs and forums remain unsurveyed this round. Next leads: automotive power-fault and persistent-memory field experience, Shepherd energy trace tools, Mayfly/InK and modern FRAM/MRAM. No code, architecture, permissions or treatment changes. No tests, local diff check or complete link audit run. Maintainer review pending.
