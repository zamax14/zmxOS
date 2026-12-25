# zmxOS implementation plan

**Status:** proposed, 2026-12-25. Phase 0 (persist research) is authorized. **Every later phase needs its own owner approval.**
Evidence so far is documentation and package metadata; nothing has been built or tested.

Related: [research index](../research/index.md), [compatibility](../compatibility/README.md), [ADRs](../docs/adr/README.md),
[validation](VALIDATION.md), [risks](RISKS.md), [open questions](OPEN_QUESTIONS.md), [state](STATE.md).

## 1. Architecture

```text
 chooser (Kirigami) ──┐
 terminal ────────────┼─> zmxos CLI (JSON) ─> resolver ─> plan + digest
 installer hand-off ──┘        │                 ▲
                               │        signed catalog (TOML -> JSON) + profile
                               ▼
        ┌── system scope: pkexec helper (recomputes plan) ─> apt | dnf5 | pacman | flatpak ─> ledger
        └── user scope: same user, never root ───────────> mise | uv | rustup | flatpak --user
```

Shared: catalog, profiles, engine, chooser, presets, tests, release job.
Per edition: package mapping, native adapter, ISO configuration, bootloader and branding details.

## 2. Contracts to freeze first

| Contract | Content | ADR |
|---|---|---|
| C1 Catalog schema | Definition, variant, recipe, evidence; closed list of install methods | 008 |
| C2 Profile schema | Logical IDs, constraints, options; migrations | 008 |
| C3 Plan and lock | Canonical JSON, digests, ordering | 007, 008 |
| C4 Adapter interface | `preview`, `apply`, `update`, `detect`, `verify`, `remove`, error codes | 007 |
| C5 Helper protocol | Input object, plan digest and native transaction digest, JSON Lines events | 009 |
| C6 Ledger | Ownership record and drift classes | 007 |
| C7 Session contract | Minimum functions each desktop session provides | 011 |
| C8 Hand-off file | Allow-listed selection written by the installer | 005 |
| C9 Build manifest | Edition, upstream, packages, hashes, commit, build ID | 003 |

Each contract has one owner, a set of fixtures and a review by someone who did not write it.

## 3. Phases

| Phase | Content | Exit criteria | Size |
|---|---|---|---|
| 0 Research | Reports, matrices, ADRs, plan | Gate A | done when [STATE](STATE.md) says so |
| 1 Spikes | S1 to S6 and S8 in disposable VMs, throwaway code | Every spike has a recorded result; affected ADRs accepted or changed | M |
| 2 Contracts and layer | S7, C1 to C6, engine, CLI, helper, adapters, signed test repository, about 25 tools, on stock VMs. Container and vendor-binary methods may move to phase 4 if no phase 2 tool uses them | AC-D01 to D06, D08; T-SEC-02, T-SEC-03, T-UPD-03, T-UPD-04 on all three bases | L |
| 3 Sessions and chooser | C7, Plasma, GNOME, Sway, rescue session, presets, chooser | AC-E01 to E04 on layer VMs; AC-D07; AC-C06 | L |
| 4 **Debian ISO, the MVP** | C8, C9, live-build, Calamares, first boot, Snapper, rescue commands, **hardware detection and drivers**, local backup and restore, signing, docs, about 63 tools, `zmxos doctor`, identity assistant, AI agents as opt-in user tools | Gates B, C, D, E and H for Debian; AC-F01 and F02 for every driver offered; AC-F04; AC-F05, G03, G04 and G05 for the tools offered | L |
| 5 Arch ISO | archiso, own Calamares package, Hyprland Experimental | Same gates for Arch, including F01 and F02 | M |
| 6 Fedora ISO | kiwi, SELinux, Remix branding | Same gates for Fedora, including F01 and F02 | L |
| 7 P1 modules | Control Center, gaming, GPU compute, local inference, wider database and DevOps catalog, remote and NAS backup | Gates F and G per module | L |

Size is relative effort (M smaller than L), not calendar time: there is no measured velocity to base dates on.
Phase 7 splits by module and may overlap phases 5 and 6.

### Spikes

| ID | Question | Pass condition | Decides |
|---|---|---|---|
| S1 | Own adapters or `mise bootstrap` for system packages? How is mise delivered? | 10 tools on 3 bases both ways; mise wins only if preview, removal and ownership hold with much less code | ADR 007, 013 |
| S2 | Do native previews match results, including pacman conflicts? | 30 selections per base with zero unreported removals | ADR 007 |
| S3 | LUKS2, ext4 `/boot`, Btrfs and Snapper restore together | Boots after restore on 3 bases, including Arch after **both** kernels were upgraded; refused only when no matching kernel exists anywhere | ADR 006 |
| S4 | Calamares on Fedora and patch 2568 | Boots with SELinux enforcing; T-INS-03 fails unpatched and passes patched | ADR 004 |
| S5 | Can the Calamares GUI be driven unattended? | Same install repeats 10 times without manual help | ADR 014 |
| S6 | ISO build on a hosted runner; reused signed chain | Fits the disk limit or documents the self-hosted need; boots with Secure Boot in OVMF | ADR 003 |
| S7 | One package through OBS to three bases | Signature, upgrade and removal work with the chosen key owner; key rotation rehearsed | ADR 013 |
| S8 | Desktop as separate image layers in the installer | GNOME-only and Plasma-only installs from one ISO; size and network needs recorded | ADR 005, 011 |

Order: S1, S2 and S3 first because they block contracts. S4 and S5 follow; S6 and S8 can run in parallel. S7 opens phase 2, because it needs an owner decision and possibly an account (Q02).

## 4. Work packages and delegation

| WP | Phase | Depends on | Output | Reviewer |
|---|---|---|---|---|
| WP1 Schemas and fixtures | 2 | S1, S2 | C1, C2, C3 and hostile fixtures | Security agent |
| WP2 Resolver and CLI | 2 | WP1 | Deterministic plans | Catalog agent |
| WP3a/b/c Adapters: apt, dnf5, pacman | 2 | WP1, C4 | One adapter and recorded fixtures each | A different adapter's author |
| WP3d Flatpak adapter | 2 | WP1, C4 | Adapter and fixtures | An adapter author |
| WP3e User-scope tools (mise, uv, rustup); vendor binaries and containers when first used | 2, 4 | WP1, C4, S1 | Adapters and fixtures | Security agent |
| WP4 Helper and ledger | 2 | C5, C6 | Root helper, fuzz tests | Independent security review |
| WP4b Packages, signed repository, keyring | 2 | S7, Q01, Q02 | `zmxos-*` packages, rotation test | Security agent |
| WP5 Catalog wave 1 | 2 | WP1 | About 25 entries | Another agent checks sources |
| WP6 QA harness | 2 | S5 | pytest, QEMU, T-* scenarios | Coordinator |
| WP7 Sessions and presets | 3 | C7 | Three sessions, rescue, reset | QA agent |
| WP8 Chooser | 3 | WP2 | Selection and review UI | Accessibility check |
| WP8b Hardware detection and drivers | 4 | WP2, WP4 | Inventory, ID-to-branch mapping, opt-in NVIDIA flow, module check before a new kernel is default, previous kernel kept; T-HW-01, T-GPU-01 | Independent review plus physical test |
| WP8c Rescue and backup | 4 | S3 | Log export, chroot helper, `zmxos-bootfix`, snapshot restore, Restic backup and restore | QA agent |
| WP8d `zmxos doctor` | 4 | WP2, WP8b | Read-only checks from RES-11 section 6.1, text and JSON | QA agent |
| WP8e Identity assistant | 4 | WP7, WP8 | Git identities, SSH and hardware keys, signing; previewed changes only | Security agent |
| WP9 Debian ISO | 4 | S3 to S6, S8, WP2 to WP8e | ISO, manifest, docs | Independent gate run |
| WP10 Arch ISO | 5 | WP9 | Same contract | Independent gate run |
| WP11 Fedora ISO | 6 | WP9, S4 | Same contract | Independent gate run |
| WP12+ P1 modules | 7 | WP5 | One module each | Per module |

Rules:
- One owner per contract and directory; separate worktrees; no agent edits another's area.
- Contracts change only through an ADR update and a check of all three adapters.
- Edition work fans out only after adapter tests pass on all bases.
- Every agent leaves a persistent result and updates [STATE](STATE.md) before hand-off.

## 5. Traceability

| Req | Phase | Acceptance criteria | ADR | Deferred or limited |
|---|---|---|---|---|
| R01 Editions | 2, 4 to 6 | AC-B01, AC-B03, AC-D08 | 001, 002 | ARM64 |
| R02 Media and installer | 3, 4 to 6 | AC-B02, AC-C01 to C07 | 003, 004, 005 | "Alongside", NTFS resize, hibernation, BIOS as supported, Live persistence |
| R03 Desktop | 3, 4 | AC-E01, E02, E03, E04 | 011 | Xfce, COSMIC, niri, several full desktops |
| R04 Catalog | 2, 4 | AC-D01 to D04, AC-C06 | 007, 008, 009 | AUR and Copr automation |
| R05 Hardware | 4 to 6 (detection, drivers), 7 (interface) | AC-C05, AC-F01, AC-F02 | 012 | Hardware Center interface; docks and webcams Unknown. If the physical NVIDIA test cannot run, the driver ships as Experimental or not at all |
| R06 Compute and AI | 4 (agents), 7 | AC-F03, F04, F05, F06 | 012 | ROCm Experimental; TensorRT unverified |
| R07 Dev and infrastructure | 2, 4 (Podman, Docker, PostgreSQL, Valkey), 7 | AC-D06, AC-G03, AC-G04 | 007 | Embedded, mobile, VirtualBox, cloud CLIs |
| R08 Gaming | 7 | AC-G01, AC-G02, AC-F06 | 012 | EAC v2 is a non-goal; Proton menu needs an account |
| R09 Control Center | 3 (chooser), 7 | AC-D07, AC-H05 | 009, 010 | Full Control Center |
| R10 Profiles | 2 | AC-D05, AC-H04 | 008 | Community profiles |
| R11 Updates and recovery | 4 to 7 | AC-H01, AC-H02 | 006 | Bootable snapshots; remote and NAS backup in phase 7 |
| R12 Security and trust | 2, 4 | AC-B04, AC-H03, AC-H04, AC-H05 | 009, 013 | TPM unlock |
| R13 Build and QA | 1, 4 to 6 | AC-B01, AC-B04, AC-B05, AC-H07 | 003, 014 | Bit-for-bit ISO |
| R14 Non-functional | all | AC-H06, AC-H07 | 002, 010 | Thresholds set after measuring |

General apps and productivity (AC-G05) enter by catalog waves from phase 4. Research criteria AC-A01 to AC-A05 belong to phase 0.

### Optional by rule
Owner decision, 2026-12-25: every tool is optional and appears both during installation and in the internal catalog of the running system. Nothing optional is preselected. Details and the first-release additions: [RES-11](../research/RES-11-developer-utilities.md). Tests: T-CAT-06, T-DX-01 to 04.

## 6. Costs with evidence
- ISO storage: 3 editions x 5 GB x 3 releases = 45 GB, about 0.65 USD per month on Cloudflare R2 after 10 GB free, at 0.0185 USD per GB-month (page read 2026-12-25; the reviewer notes that this rate applies to new subscriptions from 2027-01-01). Requests and source archives are extra.
- GitHub hosted runners: free for public repositories, 14 GB disk. Whether an ISO build fits is unknown (S6).
- VM testing: roughly one hour per configuration, inferred from upstream job medians. To be replaced by our own timings.
- Hardware: one dedicated external SSD for physical tests.
