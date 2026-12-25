# Architecture decision records

Status values: **Proposed** (evidence is documentation only), **Accepted** (owner decision or passed gate), **Rejected**, **Superseded**.
An ADR moves to Accepted only through its listed gate or an explicit owner decision. Spikes S1-S8 are defined in
[PLAN.md](../../planning/PLAN.md); T-* tests in [VALIDATION.md](../../planning/VALIDATION.md).

| ADR | Title | Status | Gate |
|---|---|---|---|
| [001](001-upstream-releases.md) | Upstream releases and lifecycle | Proposed | Owner review |
| [002](002-staging-and-edition-order.md) | Shared layer first, ISOs one at a time | Accepted (order of 2nd and 3rd ISO: Proposed) | Owner, 2026-12-25 |
| [003](003-iso-build.md) | Native ISO builder per base | Proposed | S6 |
| [004](004-installer.md) | Pinned, patched Calamares | Proposed | S4, S5 passed on Fedora; T-INS-02, T-INS-03 pending |
| [005](005-provisioning-handoff.md) | Optional software at first boot and first login | Proposed | S8, T-FLT-01, T-FLT-03 |
| [006](006-storage-and-recovery.md) | Storage layout and rollback | Accepted; encryption pending | S3 passed; T-INS-02 |
| [007](007-provisioning-engine.md) | Small engine over native managers | Accepted | S1, S2 passed |
| [008](008-catalog-and-profiles.md) | Declarative TOML catalog and profiles | Proposed | Contract review, Phase 2 |
| [009](009-privilege-separation.md) | One-shot validated root helper | Proposed | T-SEC-03 |
| [010](010-user-interface.md) | CLI contract with a small Kirigami chooser | Selection rule Accepted; rest Proposed | Phase 3 prototype |
| [011](011-desktop-sessions.md) | Desktop and session scope | Tiling part Accepted; rest Proposed | Owner, 2026-12-25; gate E |
| [012](012-gpu-drivers-and-compute.md) | GPU drivers and compute | Proposed | Physical tests |
| [013](013-supply-chain.md) | Packages, signing and trust | Proposed | S7 |
| [014](014-qa-strategy.md) | QA harness and gates | Accepted | S5 passed |
