# Research index

Consulted 2026-12-25. RES reports use documentation and package metadata only. SPK reports hold experiment results.

| ID | Topic | Report | Matrix | Status |
|---|---|---|---|---|
| RES-01 | Upstream releases, branding, related projects | [report](RES-01-upstream-releases.md) | [csv](../compatibility/RES-01.csv) | Complete for planning |
| RES-02 | ISO build, boot, reproducibility, hosting | [report](RES-02-iso-build-boot.md) | [csv](../compatibility/RES-02.csv) | Complete for planning |
| RES-03 | Installer, storage, rescue, accessibility | [report](RES-03-installer-rescue.md) | [csv](../compatibility/RES-03.csv) | Complete for planning |
| RES-04 | Desktops, sessions, theming | [report](RES-04-desktops-sessions.md) | [csv](../compatibility/RES-04.csv) | Complete for planning |
| RES-05 | Hardware, drivers, GPU compute | [report](RES-05-hardware-gpu.md) | [csv](../compatibility/RES-05.csv) | Complete for planning; physical tests pending |
| RES-06 | Catalog, engine, profiles, interface | [report](RES-06-catalog-provisioning.md) | [csv](../compatibility/RES-06.csv) | Complete for planning; S1 and S2 decide |
| RES-07 | AI agents, MCP, local inference | [report](RES-07-ai-tools.md) | [csv](../compatibility/RES-07.csv) | Complete for planning |
| RES-08 | Gaming, applications, codecs, Flatpak | [report](RES-08-gaming-apps.md) | [csv](../compatibility/RES-08.csv) | Complete for planning; legal review pending |
| RES-09 | Languages, editors, containers, cloud, databases | [report](RES-09-dev-tools.md) | [csv](../compatibility/RES-09.csv) | Complete for planning |
| RES-10 | Updates, recovery, security, licences, QA | [report](RES-10-security-recovery-qa.md) | [csv](../compatibility/RES-10.csv) | Complete for planning |
| RES-11 | Developer utilities: secrets, keys, quality, performance | [report](RES-11-developer-utilities.md) | [csv](../compatibility/RES-11.csv) | Complete for planning; not independently reviewed |
| SPK-01 | Spikes S1, S2, S3 | [report](SPK-01-phase1-s1-s3.md) | [evidence](../tests/evidence/phase1/README.md) | Done in VMs; not independently reviewed |
| SPK-02 | Spikes S4, S5 | [report](SPK-02-phase1-s4-s5.md) | [evidence](../tests/evidence/phase1/README.md) | Done in Fedora VMs; not independently reviewed |

## Coverage
| Requirement | Reports | | Catalog section | Matrix |
|---|---|---|---|---|
| R01 | RES-01, RES-10 | | 1 Base and operation | RES-01, 05, 06, 09, 10 |
| R02 | RES-02, RES-03 | | 2 Desktops | RES-04 |
| R03 | RES-04 | | 3 Terminal and shell | RES-09, 11 |
| R04 | RES-06, RES-09 | | 4 Languages | RES-09 |
| R05 | RES-05 | | 5 Editors and collaboration | RES-09, 11 |
| R06 | RES-05, RES-07 | | 6 AI | RES-07 |
| R07 | RES-09 | | 7 Hardware and GPU | RES-05 |
| R08 | RES-08 | | 8 Gaming | RES-08 |
| R09 | RES-06 | | 9 Containers and cloud | RES-09 |
| R10 | RES-06 | | 10 Databases | RES-09 |
| R11 | RES-03, RES-10 | | 11 General desktop | RES-08 |
| R12 | RES-06, RES-10 | | 12 Presets | RES-09, PLAN.md |
| R13 | RES-02, RES-10 | | 13 Catalog contract | RES-06, ADR 008 |
| R14 | RES-06, RES-10 | | 14 Candidate status | All matrices |

## Findings that shaped the plan
1. No mature project was found that ships equivalent Debian, Fedora and Arch editions. The shared contract is the main unknown, so it is proven first.
2. Calamares can close volumes on disks the user did not select. The fix was still unmerged.
3. The disk unlock prompt may ignore a non-US keyboard layout.
4. Fedora's own Live media are now built with kiwi.
5. Arch provides no signed boot chain.
6. Hyprland is official only on Arch among the three stable repositories.
7. Debian's NVIDIA package is outdated; NVIDIA's own repository is the workable route.
8. No edition has official ROCm support for consumer AMD GPUs.
9. Package names collide across distributions, so the catalog identifies tools by upstream.
10. AI agents differ in sandboxing: on by default in Codex, off in Claude Code, absent in OpenCode.

## Corrections made by the coordinator
| Topic | Correction |
|---|---|
| NVIDIA 595+ and Debian 13 | The Debian wiki limit covers the `.run` installer. NVIDIA's `debian13` APT repository lists `nvidia-open` 620.70.10 |
| Fedora versions | Some reports read `mdapi`, which lags stable. Native rows were compared with the F45 release and updates repodata; 15 were corrected. Report text may still quote the older value: **the matrix wins** |
| Conflicting levels | Seven rows assessed by two reports were aligned; the reason is in `notes` |
| Package signing | RES-06 and RES-10 did not note that OBS cannot import an external key. [ADR 013](../docs/adr/013-supply-chain.md) now separates building from signing |
| Restore rule | RES-03 and RES-10 describe an earlier, stricter refusal rule. [ADR 006](../docs/adr/006-storage-and-recovery.md) is current |
| Decoy-disk test | Comparing bytes alone would miss the Calamares fault. [VALIDATION](../planning/VALIDATION.md) T-INS-03 is current |
| QA tool | openQA was recommended by RES-03 and not adopted, see [ADR 014](../docs/adr/014-qa-strategy.md) |

Re-verified live by the coordinator: upstream releases, Podman CVE on trixie, Calamares PR 2568, Hyprland absent from Fedora 45, NVIDIA repository contents, Cloudflare R2 price.

## Evidence gaps
- Bot checks blocked parts of the Debian, Arch and Fedora wikis and docs, RPM Fusion and WineHQ pages. They were not bypassed.
- Epic's anti-cheat pages were read only through search extracts.
- `mise bootstrap` limits rest on RES-06 alone.
- Vendor OS matrices for TensorRT and oneAPI 2026 were unreadable.
- Some licences come from package metadata or are marked not captured; none was audited.
- Fedora's position on configuration-only Remixes needs a written answer.
- No officially supported ROCm GPU, Intel GPU or legacy NVIDIA card is available.
- NixOS was only skimmed.

## Revalidate
Before each phase, recheck versions, the two CVEs in the risk register, open Calamares issues and vendor repositories. Rows older than one upstream release return to Unknown.
