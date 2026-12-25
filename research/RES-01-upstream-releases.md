# RES-01: Upstream bases, lifecycle, branding and related projects

| Field | Value |
|---|---|
| Research ID | RES-01 |
| Status | Complete as desk research. **Nothing in this report has been tested.** |
| Date | 2026-12-25. Every URL was accessed on this date; other dates are given inline. |
| Scope | Lifecycle and versions of the three bases, Arch update coherence, CPU architectures, branding rules, related projects, ISO versus layer |
| Requirements | R01; parts of R11 (updates, EOL) and R12 (trust, licences, trademarks) |
| Acceptance criteria informed | AC-A01, AC-A02, AC-B01, AC-B03, AC-H01 |
| Catalog | Section 1: "Base upstream" and the native managers in "Gestores" |
| Versions evaluated | Debian 13.8, Fedora 45, Arch rolling 2026-12-25; x86_64 |
| Matrix | [`compatibility/RES-01.csv`](../compatibility/RES-01.csv) |

**Labels.** DOC: stated by a primary source. META: read in package or repository metadata. SEC: secondary source or search summary. INFERENCE: reasoned from evidence. UNKNOWN: not established.

## 1. Executive summary

1. **Targets.** Debian 13 "trixie", Fedora 45, and Arch as a dated snapshot at ISO build time. If the first Fedora ISO ships after about May 2027, target Fedora 46.
2. **Arch.** Build the ISO from one dated Arch Linux Archive (ALA) snapshot and record the date. Installed systems follow the normal Arch mirrors with full upgrades only. Use ALA for recovery, not as the default update source.
3. **Architecture.** x86_64 at each distro's stock baseline, with no v3 rebuilds. Arch is what blocks ARM64, not Debian or Fedora.
4. **Branding.** Do not name products "zmxOS Debian / Fedora / Arch Edition". Use neutral names plus factual text. Fedora has the strictest rules.
5. **Delivery order.** The owner chose the common layer first, then ISOs one at a time, starting with Debian 13. Arch second and Fedora third is proposed, not decided.
6. **Lesson from other projects.** The visible costs come from owning packages, kernels, mirrors and extra variants, and from depending on one person.

## 2. Lifecycle and versions

### 2.1 Comparison (all Candidate)

| | Debian 13.8 | Fedora 45 | Arch |
|---|---|---|---|
| Released | 13.0 on 2025-08-09; 13.8 on 2026-11-21 (DOC) | 2026-11-03 (META) | Rolling; ISO 2026.12.01 with kernel 7.3.6 (DOC) |
| End of support | Full 2028-08-09; LTS 2030-06-30 with fewer architectures (DOC) | 2027-12-08 (META) | None |
| Kernel | 6.12.117 main; 6.12.122 security; 7.3.8 backports | 7.2.11 at release; 7.3.11 updates | 7.3.11; LTS 6.18.71 |
| glibc | 2.41 | 2.44 | 2.44+ |
| systemd | 257.13 | 262.2 | 263 |
| Mesa | 25.0.7; 26.1.6 backports | 26.3.2 | 26.3.3 |
| Firmware set | 20250410; 20261019 backports | 20261124 | 20261224 |
| Plasma / GNOME Shell | 6.3.6 / 48.7 | 6.8.4 / 51.2 | 6.8.4 / 51.2 |
| Sway | 1.10.1 | 1.12 | 1.12 |
| Hyprland | 0.55.2, backports only | Absent; retired | 0.57.2 |
| Package tools | apt 3.0.4, dpkg 1.22.22 | dnf5 5.4.10.0 | pacman 7.1.0 |
| Repositories | main, contrib, non-free, non-free-firmware; security; backports | fedora, updates; updates-testing; updates-archive | core, extra, multilib; testing repos; ALA |
| Other architectures | arm64 and others | aarch64 | None official |

Version rows are META. Sources:
- Debian: [release page](https://www.debian.org/releases/trixie/); `InRelease` and `Packages.xz` under <https://deb.debian.org/debian/dists/> and <https://security.debian.org/debian-security/dists/trixie-security/>
- Fedora: [Bodhi releases](https://bodhi.fedoraproject.org/releases/); repodata for the [F45 release](https://dl.fedoraproject.org/pub/fedora/linux/releases/45/Everything/x86_64/os/) and [F45 updates](https://dl.fedoraproject.org/pub/fedora/linux/updates/45/Everything/x86_64/)
- Arch: [download page](https://archlinux.org/download/); [package search JSON](https://archlinux.org/packages/search/json/?name=linux)

**Reading Fedora versions.** `mdapi.fedoraproject.org` returned rows from `updates-testing`, which held older builds than `updates` for several packages (for example, kernel 7.2.11 against 7.3.11). Use the repodata, or check the `repo` field.

**Hyprland on Fedora.** Its package branch carries a [retirement note](https://src.fedoraproject.org/rpms/hyprland/raw/rawhide/f/dead.package): "Fails to install" (DOC). The package is in neither the F45 release nor updates repo (META).

### 2.2 Debian

- **Forky freeze:** 2027-03-15 transitions and toolchain, 2027-04-15 soft, 2027-05-15 hard. The full freeze date is not announced ([Release Team, 2026-12-15](https://lists.debian.org/debian-devel-announce/2026/12/msg00005.html)) (DOC).
- **Forky release:** no date is published. Trixie took 147 days from its first freeze to release; the same gap gives about August 2027 (INFERENCE).
- **Next point releases:** 13.9 on 2027-01-16, 13.10 on 2027-03-13, 13.11 on 2027-05-08, all subject to change ([release.debian.org](https://release.debian.org/)) (DOC).
- **Backports:** off by default, best effort, and not tested for co-installability. They end one year after forky's release ([instructions](https://backports.debian.org/Instructions/)) (DOC). Select individual packages, such as the kernel, Mesa or firmware.
- **Firmware:** the [2022 vote](https://www.debian.org/vote/2022/vote_003) chose one installer that includes non-free firmware, and the [Social Contract](https://www.debian.org/social_contract) now allows it on official media (DOC). Redistribution terms still apply per package.
- **Kernel support:** upstream projects 6.12 to end in December 2028, after Debian's full-support window ([kernel.org](https://www.kernel.org/category/releases.html)) (DOC).
- **Testing:** the same Release Team page calls security updates for testing "irregular and unreliable" (DOC). Use forky in CI only until it is released.
- **i386:** only for legacy code on amd64, with no kernel or installer ([release notes](https://www.debian.org/releases/trixie/release-notes/issues.en.html)) (DOC).

### 2.3 Fedora

- Releases come about every six months with about 13 months of updates, so users can skip one release ([life cycle](https://fedoraproject.org/wiki/Fedora_Release_Life_Cycle)) (DOC).
- Fedora 44 ends 2027-06-02. Fedora 46 is pending with EOL 2028-05-24 (META, Bodhi).
- Fedora 46 is likely around late April 2027 (INFERENCE from the scheduling rule, read through a search summary). The official schedule page was unreachable.
- Fedora moves major versions within a release: F45 went from kernel 7.2 to 7.3 in updates (META).
- `fedora-repos-archive` adds a repository holding every RPM that ever reached stable updates (META). It is a recovery source by version, not by date.

### 2.4 Arch

- No releases or EOL. Security fixes arrive only through full upgrades.
- The archive's snapshot path, not the ISO name, is the right build identifier, because the ISO ships an older kernel than the repos.

### 2.5 Proposed policy when the next upstream release lands

| Base | Rule |
|---|---|
| Debian | Stay on trixie when forky is released. Ship a forky ISO after gates pass, aiming for six months or less. Retire trixie by 2028-08-09, not at the end of LTS. |
| Fedora | Start tests at the beta. Ship N+1 within about six weeks of release. Support N until its EOL, and stop publishing N ISOs once N+1 is certified. |
| Arch | Rebuild the ISO monthly, or sooner after a "manual intervention" notice. Support only the latest ISO and fully updated systems. |

Major upgrades stay opt-in (R11). Moving between bases means exporting the profile and reinstalling (R01).

## 3. Arch update coherence

### 3.1 Rules (DOC)

- Partial upgrades are unsupported. Never run `pacman -Sy` alone or `-Sy <package>`. Treat `IgnorePkg` with care. `checkupdates` previews safely ([System maintenance](https://wiki.archlinux.org/title/System_maintenance)).
- ALA keeps daily repository snapshots, usable with one `Server=` line. Mixing ALA with live mirrors is unsafe ([ALA](https://wiki.archlinux.org/title/Arch_Linux_Archive)).
- Restoring an old date may first need `archlinux-keyring` and `ca-certificates`. The wiki also mentions disabling signature checks; zmxOS must not do that.
- Old packages eventually move to archive.org. Snapshots back to 2022-12-25 still answered (META).

### 3.2 How derivatives handle it

| Project | Model | Infrastructure | Evidence |
|---|---|---|---|
| EndeavourOS | Stock Arch mirrors plus one own repo | Low | [ISO pacman.conf](https://raw.githubusercontent.com/endeavouros-team/EndeavourOS-ISO/HEAD/airootfs/etc/pacman.conf) (META) |
| Omarchy | Stable, RC, edge and dev; stable is "one month behind" | Own mirror and package repo | [Manual](https://learn.omacom.io/2/the-omarchy-manual/68/updates) (DOC). Its stable `core.db` was dated 4 Dec, against 25 Dec on Arch (META) |
| Manjaro | Unstable, testing, stable; about two weeks of testing | Full mirror set | [Branches](https://wiki.manjaro.org/index.php/Switching_Branches); [AUR packages may stop working after updates](https://wiki.manjaro.org/index.php/Arch_User_Repository) (DOC) |
| CachyOS | Rebuilds for v3, v4 and Zen 4/5 | Build farm and mirrors | [Optimized repos](https://wiki.cachyos.org/features/optimized_repos/) (DOC) |
| SteamOS | Frozen repos per OS version (`core-3.9`, `core-3.10`) | Full vendor infrastructure | [Mirror listing](https://steamdeck-packages.steamos.cloud/archlinux-mirror/) (META) |

### 3.3 Security cost of pinning

- On 2026-10-21 Arch urged immediate upgrades because of [compromised CA certificates](https://archlinux.org/news/update-to-ca-certificates-mozilla-31311-1-to-prevent-man-in-the-middle-attacks/) (DOC). A strict one-month pin would have kept that hole open for weeks (INFERENCE).
- Adding single fixes to a pinned snapshot recreates the partial-upgrade problem and needs a security team (INFERENCE).
- How Omarchy fast-tracks fixes is UNKNOWN.

### 3.4 Options

| Option | Infrastructure | Security | Breakage risk | Verdict |
|---|---|---|---|---|
| A. Live mirrors, pre-update snapshot, news check | None | Best | Medium | **Recommended default** |
| B. Client pinned to an ALA date | None | Poor when stale | Low, but AUR drifts | Recovery, or opt-in with an age warning |
| C. Own delayed mirror | Storage, bandwidth, on-call | Needs fast-tracking | Low to medium | Reject for the MVP |
| D. Own rebuilds | Build farm | Own responsibility | High | Reject |

Option A in practice:
1. The updater shows Arch news, takes a filesystem snapshot, then runs one full `pacman -Syu`.
2. CI tests current Arch daily in a VM and publishes a small signed "last known good / known bad" date file. This warns users without hosting packages.
3. Do not point all users at ALA. The wiki says maintaining it takes significant resources.

### 3.5 AUR

Arch reported [active malicious package adoptions](https://archlinux.org/news/active-aur-malicious-packages-incident/) on 2026-06-12 (DOC). Press counts reached about 1,500 packages (SEC). AUR items should be opt-in, show the PKGBUILD diff, and never be required for a Certified capability.

## 4. Architectures and CPU baselines

| | ARM64 | x86-64 levels |
|---|---|---|
| Debian | Official [arm64](https://www.debian.org/releases/trixie/) (DOC) | [All AMD64 and Intel 64 processors](https://www.debian.org/releases/trixie/amd64/ch02s01.en.html) are supported (DOC). The exact level is not stated there |
| Fedora | [aarch64 repo tree](https://dl.fedoraproject.org/pub/fedora/linux/releases/45/Everything/) (META) | Builds are v1. The [v3 change](https://fedoraproject.org/wiki/Changes/Build_x86-64-v3_Packages) is marked stalled (DOC). Phoronix reports it was rejected for F45 and may return for F46 (SEC) |
| Arch | "No port has been approved yet" ([Ports](https://ports.archlinux.page/)) (DOC) | No official v3 repo found; third parties such as CachyOS provide one |

- The x86_64-only hypothesis holds for the MVP.
- Omarchy ships aarch64 images, but builds its own aarch64 packages ([ISO README](https://raw.githubusercontent.com/omacom/omarchy-iso/HEAD/README.md)) (DOC). EndeavourOS dropped ARM in 2024 for lack of developers and later restored it (SEC).
- CachyOS claims 5–20% gains from v3. The figure is self-reported and does not justify a build farm here.
- Record the CPU level in diagnostics, but do not gate installation on it.

## 5. Branding rules

### 5.1 Policies

| Base | Allowed | Not allowed | zmxOS action |
|---|---|---|---|
| **Debian** ([policy 2.0](https://www.debian.org/trademark)) | True statements such as "based on Debian" | The mark in a product, company or domain name; the logo in product branding; implied endorsement | Add a non-affiliation notice and credit Software in the Public Interest, Inc. as owner |
| **Fedora** ([guidelines source](https://gitlab.com/fedora/legal/fedora-legal-docs/-/raw/main/modules/ROOT/pages/trademarks.adoc)) | The "Fedora Remix" word mark and logo, with your own brand more prominent | Any other Fedora mark for derived work | Remove `fedora-logos`, `fedora-release` and `fedora-release-notes`. State prominently that this is modified software, not provided or supported by Fedora, and link to fedoraproject.org |
| **Arch** ([policy, 2021-04-18](https://terms.archlinux.org/docs/trademark-policy/)) | "Based on" or "derived from Arch Linux" | Marks beginning with "ARCH"; any commercial use without a licence | zmxOS adds outside packages, so assume it does not qualify as an Arch "Remix" |

"zmxOS" contains none of these marks. No wider trademark search on the name was done (UNKNOWN).

### 5.2 Fedora is more work than it looks

A July 2026 [Fedora Discussion thread](https://discussion.fedoraproject.org/t/practical-requirements-for-a-personal-small-fedora-remix/197924) describes a very similar project: a post-install tool plus a custom netinst ISO. This is forum discussion, not a Council ruling.
- The author reports that `fedora-logos` also owns installer, Plymouth, bootloader and GDM assets.
- `generic-release` works mechanically, but identifies the system as "Generic" and has different service presets.
- A Fedora contributor replied that third-party tools not seeing a Remix as Fedora is intentional.
- The same reply said a Fedora-only image, with a bootstrapper packaged in Fedora that offers third-party software at first boot, would be a Spin rather than a Remix.
- The author was considering dropping the ISO because of the maintenance.

Metadata check: F45 has `generic-release` 45-0.4, `generic-logos` 18.0.0 and `fedora-remix-logos` 1.0.0. `fedora-release-notes` is absent from the F45 release, updates and testing repos (META).

### 5.3 os-release

In the [specification](https://www.freedesktop.org/software/systemd/man/latest/os-release.html), `ID_LIKE` lists parent systems, `VARIANT` is display-only, and `VARIANT_ID` is for programs (DOC). Proposal:

| Case | Proposal |
|---|---|
| Layer on a stock install | Leave `os-release` alone; write a separate `/etc/zmxos-release` |
| ISO | `ID=zmxos`, `ID_LIKE=debian`, `fedora` or `arch`, a neutral `VARIANT_ID`, and `BUILD_ID` for the build. Keep the upstream release or snapshot date in `/etc/zmxos-release` |

Vendor scripts that check only `ID` will fail on the ISO. The catalog should configure repositories itself rather than run vendor detection scripts.

## 6. Related projects

| Project | Reuses | Documented cost or lesson | Reusable for zmxOS |
|---|---|---|---|
| **blendOS v5** | One tool over Arch and Ubuntu bases through "tracks" | Closest multi-base case. In April 2026 only the Arch GNOME image was called stable; other tracks had suspend and browser gaps ([post](https://blendos.co/blog/2026/04/05/blendOS-v5-distro-switching/)) (DOC) | Per-base definitions behind one config file |
| **Omakub, then Omarchy** | Omakub is a [one-command layer on Ubuntu](https://raw.githubusercontent.com/omacom/omakub/HEAD/README.md); Omarchy is an Arch product with an [ISO](https://raw.githubusercontent.com/omacom/omarchy-iso/HEAD/README.md) | The ISO is now "the supported way to install". Its instructions tell users to turn off Secure Boot (DOC) | MIT. `.buildinfo` file, signed ISO, reproducible rebuild steps, update migrations |
| **Universal Blue / Bazzite** | Fedora atomic images | Cut to [three base images](https://universal-blue.discourse.group/t/deprecation-notice-budgie-cosmic-and-sway-base-images/9019) in 2025; moved kernel work to a [shared collective](https://universal-blue.discourse.group/t/a-brighter-future-for-bazzite/11575) in January 2026 (DOC) | Apache-2.0. Do not own a kernel; drop unused variants |
| **Manjaro** | Arch with delayed repos | A team [manifesto](https://forum.manjaro.org/t/manjaro-2-0-manifesto/186171) (2026-03-09) cites lapsed TLS certificates, one person holding access, and exhausted funds (DOC, one side's account). The team registered its own [non-profit](https://itsfoss.com/news/manjaro-nonprofit-registered/) in November (SEC) | Shared access and automatic certificate renewal from day one |
| **Vanilla OS** | Ubuntu, then Debian Sid | Changed base over Ubuntu's GNOME changes and Snap ([LWN](https://lwn.net/Articles/929124/)). Two years between v2 and v3 (SEC) | GPL-3.0. Keep the base replaceable |
| **Linux Mint LMDE** | Mint on Debian as well as Ubuntu | Kept to measure dependence on Ubuntu and as a development target ([LMDE](https://www.linuxmint.com/download_lmde.php)) (DOC) | A second base keeps shared code honest |
| **Nobara** | Fedora, RPM Fusion, own repos | Calls itself a [hobby project](https://nobaraproject.org/), not for critical production (DOC) | State support limits plainly |
| **Pop!_OS** | Ubuntu LTS plus COSMIC | 26.04 arrived about seven months after Ubuntu 26.04 (SEC) | Owning a desktop delays rebasing |
| **Ubuntu autoinstall** | Declarative installer config | Publishes a [JSON schema](https://canonical-subiquity.readthedocs-hosted.com/en/latest/intro-to-autoinstall.html) (DOC) | Model for a validated profile schema |
| **mkosi** | Wraps `dnf`, `apt`, `pacman` and `zypper` | One image builder across all three bases ([README](https://raw.githubusercontent.com/systemd/mkosi/main/README.md)) (DOC) | Candidate for test images; ISO fit belongs to RES-02 |
| **EndeavourOS** | Arch directly | One extra repo | GPL-3.0. Closest to the recommended Arch model |
| **CachyOS** | Arch, rebuilt | Needs a build farm | None for the MVP |

**NixOS** was not studied in depth. Its known relevance is declarative configuration, and it uses none of the three native package managers.

I found no mature project shipping equivalent Debian, Fedora and Arch editions. That is absence of evidence, not proof.

## 7. Full ISO or post-install layer

**Decision by the owner:** build the common layer first, validate it on stock Debian, Fedora and Arch in VMs, then build ISOs one at a time, Debian 13 first. The three ISOs remain the final goal.

| | Layer on stock install | Full ISO |
|---|---|---|
| Delivers | Catalog, profiles, desktop choice, Control Center | Adds live and rescue mode, pre-install hardware checks, guided install, disk layout for rollback |
| Trademark work | Low; the user installs the real distro | High on Fedora |
| Installer, Secure Boot, firmware | Upstream's job | Ours to integrate and test |
| Hosting and signing | One small signed package or repo | Three large images, keys and retention |
| Weak point | Cannot control partitioning or snapshot layout | Cost returns with every upstream release |

| Stage | Output | Exit condition |
|---|---|---|
| 1 | Layer on all three stock installs | The same profile gives equivalent results on each base in VMs |
| 2 | Debian 13 ISO embedding the layer | Install, update and recovery gates pass |
| 3 | Arch ISO (proposed) | Same gates, plus the ALA recovery test |
| 4 | Fedora ISO (proposed) | Same gates, plus the branding check and a Council answer |

Debian goes first because it has the slowest-moving base and the longest support. Fedora is proposed last because it carries the most rebranding work. Until a base has its ISO, call it a "preview", not an edition: AC-B01 requires every announced edition to produce an ISO.

## 8. Licence, redistribution and trust

- Code licences detected by GitHub: Omarchy MIT; Universal Blue Apache-2.0; ABRoot and EndeavourOS-ISO GPL-3.0. None was detected for `CachyOS-PKGBUILDS` or `nobara-images`, so do not copy from them.
- Code licences do not grant trademark rights, and artwork needs its own check.
- An ISO makes zmxOS a redistributor, with source and notice duties. The layer mostly downloads from the origin.
- Firmware and microcode need a per-file licence review before going into any ISO. Arch declares `linux-firmware` as CC0-1.0, which looks incomplete for a firmware set (INFERENCE).
- Debian binary metadata has no licence field; use each package's copyright file.
- Upstream signature checks stay on in every channel.

## 9. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Forky and two Fedora releases are likely in 2027, during development | Keep release data in config, not code; start testing at freeze or beta |
| An Arch update breaks users | Pre-update snapshot, daily CI, news gate, ALA recovery |
| Fedora trademark breach | Neutral names; package check in CI; ask the Council before publishing |
| Vendor scripts reject `ID=zmxos` | Catalog-managed repos; detection tests |
| Debian's desktop, GPU and firmware stack lags | Selected backports; honest per-edition matrix |
| Shared code assumes newer systemd or glibc than Debian has | Use systemd 257 and glibc 2.41 as the common floor |
| Three editions overload one maintainer | Staged ISOs; no own kernel, mirror or rebuilds |

## 10. Proposed tests (none executed)

| Test ID | Purpose | Method | Success |
|---|---|---|---|
| T-R01-01 | Release identity and next-release readiness | Install each base in a VM; read the identity files; repeat on forky and the Fedora 46 beta | Edition, upstream, kernel, date and build are reported correctly; the layer applies or fails with a clear message |
| T-R01-02 | Recovery from dated or archived packages | VM: install current, go back 30 and 90 days (ALA, snapshot.debian.org) or to an earlier version (Fedora updates-archive), reboot, return to current | System boots at each step with signature checks on and no mixed-date packages |
| T-R01-03 | Arch LTS kernel fallback | VM: install `linux-lts` beside `linux`, boot it, upgrade fully, boot both | Both kernels boot before and after |
| T-R01-04 | Trixie with backports kernel, Mesa and firmware | VM first, then the reference hybrid laptop with the owner's permission: install, suspend, update, return to stock | Graphics and suspend work; removal returns to stable versions |
| T-R01-05 | Branding and `ID=zmxos` | Build in a VM; list upstream-branded files and screens; run catalog vendor installers in containers with a changed `os-release` | No forbidden marks remain; every failing vendor script is listed with a workaround |

## 11. Unknowns and source gaps

| Unknown | How to settle it |
|---|---|
| Does a netinst ISO with only added config count as a Fedora Remix? | Ask the Fedora Council in writing |
| Minimum replacement set for Fedora branding | T-R01-05 |
| Must Debian's `base-files` identity change? The policy does not say | Ask trademark@debian.org |
| Fedora 46 schedule | Recheck the official schedule page |
| Exact x86-64 level of Debian and Arch builds | Check compiler defaults in each toolchain package |
| Whether Debian offers v3 builds | Not researched |
| A separate Fedora LTS kernel | Not researched |
| zmxOS name conflicts | Trademark search |

**Source gaps**
- `wiki.debian.org` and direct Fedora Docs pages returned bot checks, which were not bypassed. The report uses Debian's main sites, the Fedora Legal source repository and the Fedora wiki life-cycle link.
- The Fedora 46 schedule host did not answer.
- The Arch security tracker returned server errors on its advisory pages.
- Items marked SEC were read as search summaries, not full articles, except where linked.

## 12. Decisions

**Made by the owner:** layer first, then ISOs one at a time; Debian 13 first.

**Still open, owner only:**
1. Edition names. "Debian / Fedora / Arch edition" are working labels, not safe product names.
2. Commercial intent, now or later. Arch forbids commercial use of its marks without a licence.
3. Confirm Arch then Fedora for the second and third ISOs.
4. Whether to release the layer publicly before the first ISO.
5. Arch default: current packages (recommended), or a delayed channel with its hosting and security duty.
6. Confirm that Debian support ends with full support in August 2028, not LTS in 2030.
7. Who contacts Fedora and Debian about trademarks. Nobody has been contacted.

## 13. Corrections to the first returned version

- Arch's kernel moved from 7.3.10 to 7.3.11 in `core` during the day.
- `mdapi` rows were first called stale. They match the `updates-testing` repository, which itself held older builds.
- Added: the Fedora Hyprland retirement note, the Fedora updates archive, firmware versions, and the confirmed result of Debian's firmware vote.
