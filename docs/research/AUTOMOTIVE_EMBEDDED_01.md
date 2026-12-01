# Automotive embedded I — fault convergence and persistent storage

2026-12-02. Follow-up to INTERMITTENT_COMPUTING_02.md. Related WP1, ADR 0005, R07/R10/R12/R22/R28. Public paper sections, issue reports and vendor document excerpts inspected. No replication.

## HIL
Abboush, Knieke and Rausch (2024), https://doi.org/10.3390/s24123733: actual ECU and real-time vehicle simulation, manual or automatic driving, programmatic CAN signal fault injection without controller model modification. Steering sensor error propagated across steering, vehicle dynamics and engine. Concurrent accelerator/RPM faults also tested. Earlier work https://doi.org/10.3390/s22041360. Transfer: synthetic bench experiments with combined stale/delayed inputs, interrupted communication, and independent resets. Signal injection does not substitute for electrical faults or prove clinical validity.

## Persistent storage
Nordic documentation https://nrfconnectdocs.nordicsemi.com/ncs/latest/nrf/app_dev/data_storage.html describes Zephyr NVS atomic operations and wear leveling. Counterexamples in developer reports:
- https://github.com/zephyrproject-rtos/zephyr/issues/8367 (2018): interrupted write recovery design discussion.
- https://github.com/zephyrproject-rtos/zephyr/issues/80835 (2024): STM32G0C1KE, Zephyr 3.4.0, ~600 ms shutdown budget; field boot hangs after corrupted storage, flash ECC handling discussed.
- https://github.com/zephyrproject-rtos/zephyr/issues/103029 (Jan 2026, closed): interrupted final allocation metadata write leaves sector logically exhausted but not closed; native_sim reproduction, mount failure.
- https://github.com/zephyrproject-rtos/zephyr/discussions/108312 (June 2026): NXP developer reports flash read latency mismatch between boot configuration and driver caused XIP fetch corruption; simple examples worked but storage initialization hung. Board fix reported verified.
- https://github.com/espressif/esp-idf/blob/master/docs/en/api-reference/storage/nvs_flash.rst : unstable supply may cause incomplete erase and eventual initialization failure. Distinct implementation, similar failure class.
Do not infer applicability to pinned NCS 3.2.1 without dependency SHA and regression tests. Distinguish integrity, mount availability, bounded recovery and evidence loss.

## Memory technology
ST automotive EEPROM AN2440 https://www.st.com/resource/en/application_note/an2440-embedded-ecc-in-f8h-process-automotive-eeprom-device-architecture-and-related-application-guidelines-stmicroelectronics.pdf : interrupted ECC word update can affect neighboring bytes within same four-byte word. Infineon AN302 https://www.infineon.com/ja/gated/infineon-an302-f-ram-spi-read-and-write-internal-operation-and-data-protection-applicationnotes-en_6e03fd50-12a6-4926-9f39-6083d4d8032c : FRAM still requires supply ramp and chip select constraints. Everspin 2020 comparison https://www.everspin.com/file/157522/download : specific Fujitsu MB85R4M2T FRAM 450 us startup/150 uA standby versus MR2A16ACYS35 MRAM 2 ms/9 mA; vendor proposes power gating. Not technology-wide benchmarks. Check current parts, availability and datasheets before selection.

## Proposed research
Test interrupted writes at record/metadata/sector rollover/erase boundaries, repeated reboot during recovery, storage inaccessible at boot, and independent peripheral restarts. Measure startup bound, explicit evidence loss, persistence energy and recovery behavior. Compare flash journal, external FRAM/MRAM and stateless restart under identical synthetic workloads; do not make persistence a prerequisite for unrelated functions unless justified. Record exact SDK revisions and power traces. No real pump connections, changes to treatment, implementation or architecture. No local diff check, tests or full link audit. Independent automotive power integrity sources and modern memory field evidence remain future work; no certification claims.
