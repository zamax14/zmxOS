# RES-10: updates, recovery, security, supply chain, licensing and QA

| Field | Value |
|---|---|
| Research ID | RES-10 |
| Date | 2026-12-25 |
| Status | Desk research complete. **Nothing here has been tested.** |
| Scope | Updates, snapshots and rollback, backup, security baseline, supply chain, privacy, licensing of zmxOS, QA, performance metrics |
| Requirements | R11, R12, R13 (QA), R14 |
| Acceptance criteria | AC-H01 to AC-H07; tests also map to AC-B02, B04, C01 to C04, C07, D05, D08, E01, F02 |
| Catalog | SOFTWARE_CATALOG.md section 1, rows "Archivos/backup" (snapshot and backup tools only) and "Seguridad/credenciales" (all candidates) |
| Bases evaluated | Debian 13.8 trixie, Fedora 45, Arch rolling at 2026-12-25; x86_64 |
| Machine-readable data | [compatibility/RES-10.csv](../compatibility/RES-10.csv) |

**Evidence labels**

| Label | Meaning |
|---|---|
| DOC | A primary source says so |
| META | Seen in package metadata |
| INFERENCE | Reasoned from evidence or general knowledge, not confirmed by a source |
| UNKNOWN | Not established |

All URLs were accessed on 2026-12-25 unless a line says otherwise. A package existing in a repository does not prove that it works.

**Inputs from the project owner and coordinator**
- The common layer comes first, then the ISOs. The first ISO is Debian 13.
- Storage layout: Btrfs root with a separate ext4 `/boot`, managed with Snapper.
- Restore is refused when kernel and modules do not match.
- Physical tests are allowed from a dedicated external SSD on the reference hybrid-graphics laptop, with permission asked before each test.
- Test tooling runs in a container, because `swtpm` and `xorriso` are absent on the host.

## 1. Executive summary

| Topic | Recommendation |
|---|---|
| Updates | Use native tools only. Ship one small signed zmxOS repo per base that never overrides an upstream package. |
| Automatic updates | Debian: security only. Fedora: download and notify. Arch: notify only, always a full `-Syu`, gated on Arch news. |
| Recovery | One contract for all three: Snapper on a Btrfs root, native package hooks, restore from the Live ISO. Snapshot boot menus wait until after the MVP. |
| ext4 root | Offer it as "no system rollback": previous kernel plus backup. Timeshift in rsync mode is an option. |
| Backup | Default engine Restic, with Déjà Dup as GUI. Alternative: Borg 1.4 with Vorta. |
| Hardening | Keep upstream security modules, sudo and user namespaces. SSH off. One firewalld policy everywhere. |
| Signing | One OpenPGP hierarchy with an offline primary key. Add GitHub attestations if ISOs are built in Actions. Skip TUF. |
| AUR and Copr | Never a default source; opt-in, pinned and reviewed. |
| Licence | Code GPL-3.0-or-later, catalog data CC0-1.0, docs and art CC BY-SA 4.0, name and logo reserved. |
| QA | pytest driving QEMU over QMP and serial, in a container. Do not self-host openQA for the MVP. |

**Four findings that change plans**
1. Fedora's bootable-snapshot feature did not land in Fedora 45. Its owner says the snapm Btrfs plugin was not finished in time and they will try again for Fedora 46 (DOC, [discussion, 2026-09-21](https://discussion.fedoraproject.org/t/change-btrfs-with-full-system-snapshots-using-snapm-and-boom-available-in-fedora-45/202542)).
2. Arch has no working CVE feed. The [tracker](https://security.archlinux.org/) returned HTTP 500 on repeated requests, and the [wiki](https://wiki.archlinux.org/title/Arch_Security_Team) says it is "currently not updated" (DOC). `arch-audit` depends on it.
3. The AUR had active malware campaigns in 2026 (DOC, [Arch news, 2026-06-12](https://archlinux.org/news/active-aur-malicious-packages-incident/)).
4. Each file in a GitHub release must be under 2 GiB (DOC, [GitHub](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)). A larger ISO needs other hosting or splitting.

## 2. Updates

### 2.1 Per base

| | Debian 13 | Fedora 45 | Arch |
|---|---|---|---|
| Normal upgrade | apt 3.0.4 (META) | dnf5 5.4.10.0 (META) | `pacman -Syu`; partial upgrades unsupported ([DOC](https://wiki.archlinux.org/title/System_maintenance)) |
| Unattended | `unattended-upgrades` 2.12. Default origins are Debian and Debian-Security ([DOC](https://sources.debian.org/data/main/u/unattended-upgrades/2.12/data/50unattended-upgrades.Debian)). | `dnf5-plugin-automatic`. Defaults: download yes, apply no, reboot never; `security` type available ([DOC](https://dnf5.readthedocs.io/en/latest/dnf5_plugins/automatic.8.html)). | None recommended. `checkupdates` for notification. |
| Kernels kept | Versioned packages coexist. Exact number kept: UNKNOWN. | `installonly_limit` defaults to 3 upstream; the running kernel is protected ([DOC](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html)). A Fedora override was not checked. | None. Install `linux-lts` 6.18.71 as fallback (META). |
| Offline apply | PackageKit (INFERENCE) | dnf5 `offline` and `system-upgrade` ([DOC](https://dnf5.readthedocs.io/en/latest/commands/system-upgrade.8.html)) | None identified |
| Major upgrade | Release to release. Notes ask for at least 768 MB in `/boot` ([DOC](https://www.debian.org/releases/trixie/release-notes/issues.en.html)). | At most two releases ahead ([DOC](https://docs.fedoraproject.org/en-US/quick-docs/upgrading-fedora-offline/)) | Not applicable |
| End of support | Security to 2028-08-09, LTS to 2030-06-30 ([DOC](https://wiki.debian.org/LTS)) | Four weeks after N+2 ([DOC](https://docs.fedoraproject.org/en-US/releases/lifecycle/)); 2027-12-08 per the coordinator baseline | Rolling |

- **Size of `/boot`:** the separate ext4 `/boot` must hold several kernels and initramfs images. Debian's 768 MB is a floor for one distribution's upgrade, not a target. The right size is UNKNOWN and comes from T-UPD-01 and T-UPD-02.
- **Why Arch must not self-update:** the 2026-09-22 news says mkinitcpio 42 and later needs manual intervention for TPM2-unlocked LUKS (DOC, [news](https://archlinux.org/news/mkinitcpio-42-requires-manual-intervention-for-tpm2-based-unlocking-of-luks-devices/)). The [news feed](https://archlinux.org/feeds/news/) carried at least three other titles in 2026 that announce manual intervention or breaking changes (kea, varnish, virtualbox-ext-vnc).
- **News gate:** `informant` 0.6.0 is in Arch `extra` (META). The wiki lists it as a hook that stops an update when news is unread (DOC).
- **apt undo:** history undo, redo and rollback arrived in apt 3.1.7, so trixie lacks them (DOC, [changelog](https://salsa.debian.org/apt-team/apt/-/raw/main/debian/changelog)).
- **DNF4:** its removal is an accepted Fedora 46 change (DOC, [change set](https://fedoraproject.org/wiki/Releases/46/ChangeSet)). Build only on dnf5.

### 2.2 Decoupled zmxOS layer
- Every package is named `zmxos-*` and carries its own Origin or Vendor. None replaces an upstream name.
- **Debian:** deb822 source with `Signed-By`, plus an explicit unattended-upgrades origin, since the defaults exclude it.
- **Fedora:** `gpgcheck=1` and a zmxOS Vendor tag. Fedora 46 plans to [disable vendor change by default](https://fedoraproject.org/wiki/Changes/DisableVendorChangeByDefault), which helps isolation (DOC).
- **Arch:** a separate repo with `SigLevel = Required`, listed after the official ones.
- Removing the zmxOS repo must leave a working upstream system (T-UPD-04).

### 2.3 At upstream end of life
1. Warn in the Control Center well before the date.
2. Stop publishing that ISO and mark the release unsupported.
3. Offer the native major upgrade after a backup; never start it automatically.
4. Freeze the zmxOS repo for that release instead of deleting it.

## 3. Snapshots and rollback

### 3.1 Tools

| Tool | Debian 13 | Fedora 45 | Arch | Verdict |
|---|---|---|---|---|
| Snapper | 0.10.6 | 0.13.0 | 0.13.2 | **Selected**: in all three |
| Timeshift | 24.06.6 | 25.12.4 | 26.11.3 | Btrfs mode needs `@` and `@home` and GRUB2; "Fedora is not fully supported" ([README](https://github.com/linuxmint/timeshift)). Rsync mode suits ext4. |
| btrbk | 0.32.6 | 0.32.7 | 0.32.7 | Btrfs replication; not a rollback interface |
| btrfs-assistant | 2.1.1 | 2.2 | 3.1.0 | Optional GUI; not evaluated in depth |
| grub-btrfs | absent | absent | 4.14 | zmxOS would have to package it for two bases |
| limine-snapper-sync | absent | absent | AUR 1.33.3 | Rejected for the MVP |
| snapm | absent | 0.8.0 | absent | Re-evaluate at Fedora 46 |
| boom-boot | absent | 1.6.9 | absent | Not selected |

All cells are META. `limine` itself is absent from Debian and Fedora 45. The `limine-snapper-sync` [PKGBUILD](https://aur.archlinux.org/cgit/aur.git/plain/PKGBUILD?h=limine-snapper-sync) downloads a GraalVM binary in order to build.

### 3.2 Hooks

| Base | Hook | Evidence |
|---|---|---|
| Debian | `/etc/apt/apt.conf.d/80snapper`, shipped by the snapper package | META, [file list](https://packages.debian.org/trixie/amd64/snapper/filelist) |
| Fedora | `libdnf5-plugin-actions`; its manual includes a Snapper pre/post recipe | [DOC](https://dnf5.readthedocs.io/en/latest/libdnf5_plugins/actions.8.html) |
| Arch | `snap-pac` 3.0.1 | META; last upstream push seen was 2022-01, so treat it as dormant |

`python3-dnf-plugin-snapper` is still in Fedora 45 but belongs to DNF4. Do not use it.

### 3.3 Is one mechanism possible for all three?
- **Create, list and restore:** yes, with Snapper (INFERENCE; T-REC-01 per edition).
- **Boot a snapshot from the menu:** not today. Only Arch packages a tool for it.
- Read-only snapshots can fail to start a desktop because services need a writable `/var`. The grub-btrfs overlay hook does not work with a systemd-based initramfs (DOC, [ArchWiki](https://wiki.archlinux.org/title/Snapper)).
- I found no upstream Snapper integration for systemd-boot on these bases, only [forum reports](https://discuss.cachyos.org/t/systemd-boot-and-snapper/2419) (UNKNOWN whether one exists elsewhere).

### 3.4 Consequences of a separate ext4 `/boot`
A root snapshot contains the modules but not the kernel image. After a rollback the two can differ.
- **Rule:** before restoring, list the module directories in the target snapshot and the kernels in `/boot`. If none match, refuse and say why (T-REC-02).
- **Debian and Fedora:** several installed kernels make a match more likely. Pruning must not remove a kernel that a retained snapshot needs, or those snapshots must be marked not restorable.
- **Arch:** the package replaces the kernel in place. The [Snapper wiki page](https://wiki.archlinux.org/title/Snapper) describes copying the boot partition into the root before a kernel update. `linux-lts` stays installed, but it is upgraded too, so it covers a bad kernel rather than an old snapshot.
- The benefit is that GRUB does not have to unlock an encrypted `/boot` (INFERENCE).

### 3.5 What rollback does not cover
- `/home`, unless it is snapshotted separately
- databases and container data under `/var/lib`, which should be separate subvolumes; the package database must stay on root
- the ESP, `/boot`, firmware and Secure Boot variables
- disk failure, theft or filesystem corruption
- data migrations an application has already made in the user's files

### 3.6 ext4 root and LVM
- With ext4 there is no system rollback. The interface must say so before installation.
- LVM with Boom is packaged for Fedora only among the three, and adds a second storage model. Skip it.

## 4. Backup

| Tool | Debian 13 | Fedora 45 | Arch | Notes |
|---|---|---|---|---|
| **Restic** (default) | 0.18.0 | 0.19.1 | 0.20.0 | AES-256-CTR with Poly1305 ([DOC](https://restic.readthedocs.io/en/stable/100_references.html)). No scheduler ([DOC](https://restic.readthedocs.io/en/stable/040_backup.html)); use a systemd timer. |
| **Déjà Dup** (default GUI) | 45.2 | 50.2 | 50.2 | Flathub 50.2. Upstream uses Restic ([README](https://gitlab.gnome.org/World/deja-dup)). The default engine in 45.2 is UNKNOWN, so prefer Flathub on Debian. |
| Borg (alternative) | 1.4.0 | 1.4.5 | 1.4.5 | Borg 2 is beta with no upgrade between betas ([README](https://github.com/borgbackup/borg)) |
| Vorta | 0.10.3 | 0.11.4 | 0.12.2 | Qt GUI for Borg |
| Pika | none | none | 0.8.4 | Flathub 0.8.4. "Does not support complete system recovery" ([README](https://gitlab.gnome.org/World/pika-backup)). |
| Kopia | none | 0.23.1, testing only | AUR 0.23.1 | Weak packaging; skip |
| rclone | 1.60.1 | 1.76.1 | 1.76.1 | Transport, not versioned backup |

Rules: no schedule without opt-in, the passphrase lives in the desktop keyring, and setup ends with a trial restore of one file. Restoring a Restic repository on another edition is T-REC-04.

## 5. Security baseline

### 5.1 Per base

| | Debian 13 | Fedora 45 | Arch | zmxOS |
|---|---|---|---|---|
| Security module | AppArmor is the kernel default ([config](https://salsa.debian.org/kernel-team/linux/-/raw/debian/6.12/trixie/debian/config/config)); SELinux compiled but off ([wiki](https://wiki.debian.org/SELinux)) | SELinux policy 45.35 (META); enforcing by default (INFERENCE) | AppArmor and SELinux built, neither in `CONFIG_LSM` ([config](https://gitlab.archlinux.org/archlinux/packaging/packages/linux/-/raw/main/config.x86_64)) | Keep upstream; AppArmor opt-in on Arch |
| Firewall | nftables must be enabled by hand ([wiki](https://wiki.debian.org/nftables)) | The Workstation zone opens TCP and UDP 1025–65535, plus ssh and samba-client ([zone file](https://src.fedoraproject.org/rpms/firewalld/raw/f45/f/FedoraWorkstation.xml)) | None active (INFERENCE) | firewalld 2.3.1 / 2.5.2 / 2.5.2 |
| Root account | Disabled, with sudo, if the root password is left empty ([DOC](https://www.debian.org/releases/trixie/amd64/ch06s03.en.html)) | UNKNOWN | Manual | Locked root, sudo user |
| SSH server | UNKNOWN | UNKNOWN | Off until enabled (INFERENCE) | Off unless chosen |
| ptrace | Yama built in | Restricted until a debugging tool is installed ([change](https://fedoraproject.org/wiki/Changes/Restrict_ptrace_by_default)) | Yama built in | Leave as is |

### 5.2 Decisions
- **User namespaces stay enabled.** Bubblewrap dropped setuid mode in 0.12 and requires them (DOC, [ArchWiki](https://wiki.archlinux.org/title/Bubblewrap)). Trixie has 0.12.0; Fedora 45 and Arch have 0.13.1 (META). Disabling them breaks Flatpak and probably browser and agent sandboxes. For the same reason, `linux-hardened` is not a default.
- **AppArmor on Debian:** the package ships profiles for flatpak, chromium, code, steam and `unprivileged_userns` (META). Whether Debian enforces that restriction is UNKNOWN.
- **Firewall:** under Fedora's zone, a development database bound to all interfaces is reachable from the LAN (INFERENCE). I recommend one stricter zone on all editions with a visible toggle. It departs from Fedora, so the owner decides.
- **sudo, not run0:** documentation and third-party tools assume sudo (INFERENCE).
- **LUKS2** with distribution defaults, recommended for laptops. TPM2 unlock is Experimental, given the Arch news in section 2.1.
- **Minimal hardening:** locked root, firewall on, SSH off, signed repos, security updates, services bound to localhost. No custom sysctl set.

### 5.3 Credential and security tools

| Tool | Debian 13 | Fedora 45 | Arch | Position |
|---|---|---|---|---|
| GnuPG | 2.4.7 | 2.4.9 | 2.4.9 | Present |
| age | 1.2.1 | 1.3.2 | 1.4.0 | Optional |
| pass | 1.7.4 | 1.7.4 | 1.7.4 | Optional |
| KeePassXC | 2.7.10 | 2.8.0 | 2.8.0 | Optional |
| gnome-keyring | 48.0 | 51.1 | 51.1 | Follows the desktop |
| KWallet | 6.13.0 | 6.33.0 | 6.33.0 | Follows the desktop |
| oo7 | absent | 0.7.3 | 0.7.3 | Listed in the Fedora 45 [change set](https://fedoraproject.org/wiki/Releases/45/ChangeSet) as a Secret Service provider |
| Bitwarden | Flathub 2026.11.2 | Flathub 2026.11.2 | 2026.3.1 | Optional. Flathub marks the licence as proprietary; Arch lists GPL-3.0-only. |
| 1Password | vendor apt repo | vendor rpm repo | AUR 8.12.50, vendor account | Optional, proprietary, paid ([vendor docs](https://support.1password.com/install-linux/)) |
| usbguard | 1.1.3 | 1.1.4 | 1.1.4 | Explicit opt-in; a missing policy could block the keyboard (INFERENCE) |
| UFW | 0.36.2 | 0.35 | 0.36.2 | Not selected; firewalld is the common choice |
| OpenSSH | 10.0p1 | 10.6p1 | 10.6p2 | Client present, server opt-in |

- Only one Secret Service provider should run per session.
- The Arch AUR package for 1Password is maintained by a vendor account, but the AUR policy still applies.
- No login, vault or key ever enters a profile.

## 6. Supply chain

### 6.1 Signing options

| Option | Benefit | Problem | Decision |
|---|---|---|---|
| OpenPGP | apt, rpm and pacman already need it | Key handling | **Primary** |
| minisign | Simple; 0.12 / 2.0.1 / 2.0.1 | A second key system | Skip |
| cosign | Keyless with a transparency log | 2.5.0 in trixie, 3.1.3 in Arch, no Fedora 45 package by that name | CI side only |
| GitHub attestations | SLSA v1.0 Build Level 2 alone, Level 3 with reusable workflows ([DOC](https://docs.github.com/en/actions/concepts/security/artifact-attestations)) | Covers only what Actions builds | **Secondary** |
| TUF | Threshold roles, protection against stale metadata | No native client in apt, dnf or pacman (INFERENCE) | Not worth it for one maintainer |

GitHub attestations for public repos are written to a public, immutable transparency log (DOC). Nothing private may appear in the workflow identity.

### 6.2 Key practice for one maintainer (INFERENCE, from general practice)
1. Offline primary key, certify-only, on two encrypted offline media.
2. Separate signing subkeys for repos and ISOs, with expiry dates. A hardware token is preferable.
3. Printed revocation certificate; fingerprint published in at least two independent places.
4. A `zmxos-keyring` package carries the current and next key, so rotation reaches users before it is needed.
5. CI never holds the primary key. ISOs are signed by hand after the gates pass.
6. Against stale metadata: `Valid-Until` for apt, `repo_gpgcheck=1` for dnf, signed databases for pacman.

If a subkey leaks: revoke it, publish the new keyring signed by the primary key, re-sign the repos and announce it. If the primary key leaks, users must install a new keyring by hand. Rehearse the first case in T-SEC-02.

### 6.3 SBOM and vulnerability data
- The native package list is the source of truth. Add an SPDX file generated from it or by Syft.
- Syft scans directories ([DOC](https://oss.anchore.com/docs/guides/sbom/scan-targets/)). Run it on the built root filesystem, not the ISO.
- Syft is in Arch, only in testing for Fedora 45, and not in trixie. Run it from a container. Its accuracy on the rpm and pacman databases is UNKNOWN (T-SEC-05).
- Debian's [tracker JSON](https://security-tracker.debian.org/tracker/data/json) and Fedora's [Bodhi](https://bodhi.fedoraproject.org/updates/?releases=F45&type=security) answered on the check date.
- For Arch, watch the news feed and keep the system current. Do not advertise a vulnerability report.

### 6.4 AUR and Copr
- In June 2026, attackers adopted orphaned packages and pushed malicious updates (DOC, [LWN](https://lwn.net/SubscriberLink/1077619/f7b07c5489fdd43a/)).
- Press counts range from about 400 to over 1,500 packages. I saw them only in search summaries, so no figure is confirmed.
- In late July, Arch disabled adoptions and then pushes (DOC, [aur-general](https://lists.archlinux.org/archives/list/aur-general@lists.archlinux.org/message/YPJ3FQYJTJXXY3RUXCYLMHUKHLIUNVFF/)). The [AUR site](https://aur.archlinux.org/) now describes an adoption request type added against these attacks.

**Policy**
1. No AUR helper preinstalled, and nothing in the default profile comes from the AUR.
2. An AUR catalog entry is Experimental, pinned to a reviewed commit, shows the diff on update and builds unprivileged.
3. If a tool matters and its licence allows, build it into the zmxOS repo instead.
4. Copr projects belong to individual users. Apply the same rules and restrict each repo to named packages.

### 6.5 EU Cyber Resilience Act (not legal advice)
- Applies from **2027-12-11**. Article 14 reporting applies from 2026-09-11 and Chapter IV from 2026-06-11 (DOC, [Regulation 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402847)).
- Free software not monetised by its maker is not treated as a commercial activity. Accepting donations without intending a profit is not either (DOC, recitals).
- A "steward" is a legal person, so an individual cannot be one (DOC). Steward reporting starts 2027-12-11 (DOC, [Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)).
- INFERENCE: an individual publishing zmxOS free of charge is probably out of scope. Selling images, paid support beyond cost, or requiring personal data could make the owner a manufacturer.
- The Commission's July 2026 guidance PDF could not be read. I used a [summary by the Open Regulatory Compliance group](https://orcwg.org/blog/ec-cra-guidelines/), a secondary source.
- Cheap preparation: `SECURITY.md`, a private reporting channel, an SBOM and a stated support period.

## 7. Privacy
- No zmxOS telemetry in the MVP. If it is ever added, it is opt-in with purpose, retention and revocation documented.
- Logs stay local. The export writes one file, redacts by allowlist, shows a preview and never uploads.
- Redact hostname, usernames, home paths, IP and MAC addresses, serial numbers, SSIDs, tokens and private repo URLs.
- Fedora repos set `countme=1` (DOC, [repo file](https://src.fedoraproject.org/rpms/fedora-repos/raw/f45/f/fedora.repo)). Once a week, one metalink request carries a flag used to estimate system counts ([DOC](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html)). Leave it on, document it and show how to disable it.
- Other upstream traffic (connectivity checks, crash reporters, editors, browsers, AI CLIs) is UNKNOWN here. T-PRIV-02 captures it.

## 8. Licensing zmxOS (not legal advice)

| Option | Consequence |
|---|---|
| **GPL-3.0-or-later** (code) | Compatible with Calamares modules and LGPL Qt. Keeps forks open. |
| Apache-2.0 | Patent grant; usable with GPLv3 but not GPLv2-only code. Allows closed forks. |
| MIT | Simplest and compatible, but no patent text or copyleft |
| MPL-2.0 | File-level copyleft; adds complexity without a clear gain here |
| **CC0-1.0** (catalog data) | Free reuse by other projects, no attribution burden |
| **CC BY-SA 4.0** (docs, art) | Attribution and share-alike; not for code |

- The compatibility statements are INFERENCE: the FSF licence list could not be read during this research.
- Calamares carries several licences, declared per file (DOC, [README](https://codeberg.org/Calamares/calamares)). The GPL-3.0-or-later status of its core comes from the coordinator's brief and was not re-verified.
- Qt is offered under LGPLv3, with some modules GPL-only ([DOC](https://doc.qt.io/qt-6/licensing.html)). Check each module used.
- Tools run as separate processes (Snapper, Restic, Borg) do not constrain the zmxOS licence (INFERENCE).
- The repo has no top-level licence file, so reuse rights are currently undefined.

**Source duties when shipping ISOs**
- Publishing an ISO means redistributing GPL binaries.
- GPLv3 section 6(d) lets the source sit on a third party's server, but "you remain obligated to ensure that it is available" ([text](https://www.gnu.org/licenses/gpl-3.0.txt)). The GPLv2 wording could not be fetched and needs its own review.
- Public source locations exist: [Debian snapshots](https://snapshot.debian.org/), the [Fedora source tree](https://dl.fedoraproject.org/pub/fedora/linux/releases/45/Everything/) and [Arch sources](https://sources.archlinux.org/sources/packages/).
- The Arch archive moves old packages out after a few years ([DOC](https://wiki.archlinux.org/title/Arch_Linux_Archive)).
- Safest approach: at build time, archive the exact source packages for each published ISO and keep them as long as the ISO is offered.
- Proprietary items such as 1Password are installed from the vendor and never placed in the ISO.

## 9. QA

### 9.1 Tooling

| Option | Verdict |
|---|---|
| **pytest + QEMU (QMP, serial) + testinfra** | **Selected.** testinfra: Debian 10.2.2, Fedora 10.2.2, Arch 11.0.0 (META). |
| os-autoinst alone | Fallback if screen matching becomes necessary. In Debian and Fedora, not in Arch repos. |
| Self-hosted openQA | Recommends 2 cores, 8 GB RAM and 40 GB disk per worker ([DOC](https://open.qa/docs/)). A 14 GB host fits one worker. |
| Avocado | Not in trixie, Fedora 45 or the Arch repos. Rejected. |

The tools live in one test container that receives only `/dev/kvm` and a work directory. It needs no privileged mode for QEMU user networking (INFERENCE).

### 9.2 Where tests run

| Place | Limits | Use |
|---|---|---|
| GitHub standard runner, public repo | 4 CPU, 16 GB RAM, 14 GB SSD ([DOC](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)). GitHub documents a [KVM udev step](https://github.blog/changelog/2024-04-02-github-actions-hardware-accelerated-android-virtualization-now-available/) but says nested virtualization is [not officially supported](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners). | Unit tests, repo builds, one smoke install |
| Laptop with KVM | 14 GB RAM: plan on two 4 GB VMs at once (INFERENCE) | Full installs, encryption, upgrades, faults, Secure Boot with OVMF and swtpm |
| Laptop booted from the external SSD | Permission before each test | GPU, Wi-Fi, Bluetooth, audio, suspend, real Secure Boot firmware |

Software rendering in a VM proves that a session starts. It does not prove GPU support.

**Safety rules for the external SSD** (INFERENCE)
1. Select the target by serial number, never by device name.
2. Record checksums of the internal disk's partition table and ESP before and after. Any difference is a failure.
3. Keep the ESP on the external SSD and use the removable-media boot path. An installer may otherwise write a firmware boot entry on the laptop.
4. Pass T-INS-03 in a VM before any physical installation.
5. Leave the owner's Secure Boot keys unchanged.

### 9.3 Upstream tests to reuse as reference
- **Fedora** [os-autoinst-distri-fedora](https://forge.fedoraproject.org/quality/os-autoinst-distri-fedora): `disk_guided_encrypted`, `disk_guided_multi`, `disk_guided_free_space_postinstall`, `disk_custom_btrfs_preserve_home`, `upgrade_run`, `rescue_mode_encrypted`, `_secure_boot_fallback`, `base_selinux`.
- **Debian** [openQA](https://openqa.debian.net/): live install with Calamares, dual boot with Windows 10 and 11, rescue, Btrfs. `autopkgtest` 5.49 covers packages.
- **Arch:** archiso's `run_archiso` starts an ISO in QEMU ([README](https://gitlab.archlinux.org/archlinux/archiso/-/raw/master/README.rst)). arch-boxes publishes ready base images ([README](https://gitlab.archlinux.org/archlinux/arch-boxes/-/raw/master/README.md)). I found no installer suite in either.

### 9.4 Canonical test IDs

These IDs are used by the whole project. The same ID may run in a VM or on hardware; the evidence record states which.

| ID | Test | Pass condition | AC | Where |
|---|---|---|---|---|
| T-ISO-01 | Boot Live under UEFI | Desktop and terminal usable | B02, E01 | CI or laptop |
| T-ISO-02 | Boot with Secure Boot enforced | Boots; firmware reports it enabled | B02, F02 | Laptop, then physical |
| T-ISO-03 | Verify hash, signature and manifest | Valid ISO accepted, altered ISO rejected | B04, H03 | CI |
| T-INS-01 | Install on an empty disk | Reboot, login, desktop | C01, C03 | Laptop; one in CI |
| T-INS-02 | Install with LUKS | Unlocks and boots | C02 | Laptop |
| T-INS-03 | Decoy disks: hash two unselected disks | Hashes identical before and after | C02 | Laptop |
| T-INS-04 | Install beside an existing OS | Both boot; other partitions unchanged | C02 | Laptop |
| T-INS-05 | Install or fall back without network | Behaves as announced | C04 | Laptop |
| T-FLT-01 | Cut the network mid-install | No false success; retry works | C07 | Laptop |
| T-FLT-02 | Fill the disk | Clear error; no false success | C07 | Laptop |
| T-FLT-03 | Kill the installer and power-cut the VM in each phase | Retry or rescue works as documented | C07 | Laptop |
| T-UPD-01 | Update from the last supported release | User, data, profile and apps intact after reboot | H01 | Laptop |
| T-UPD-02 | Major upgrade: Fedora N to N+1; Debian rehearsal towards forky | Boots; zmxOS layer still works | H01 | Laptop |
| T-UPD-03 | Arch update gate | Unread news blocks; no partial upgrade path | H01 | CI container |
| T-UPD-04 | Remove the zmxOS repo | Upstream updates still work | D08, H01 | CI container |
| T-REC-01 | Broken update, restore from Live | Previous state boots | H02 | Laptop |
| T-REC-02 | Restore with a kernel and module mismatch | Refused with a clear reason | H02 | Laptop |
| T-REC-03 | Boot the previous kernel or `linux-lts` | Desktop reached | H02 | Laptop |
| T-REC-04 | Back up, wipe, restore on another edition | File hashes match | H02 | Laptop |
| T-SEC-01 | Inspect security module, firewall, sshd, open ports, root state, user namespaces | Matches the declared baseline | H03 | CI or laptop |
| T-SEC-02 | Wrong, expired and rotated repo keys | Bad keys rejected; rotation works | H03 | CI container |
| T-SEC-03 | Hostile profiles and catalog entries | Rejected; nothing executed | D05, H04 | CI |
| T-SEC-04 | Secret scan of ISO, repo and logs | No finding | H04 | CI |
| T-SEC-05 | Compare the SBOM with the native package list | Same packages and versions | B04 | CI |
| T-PRIV-01 | Redaction on seeded fake secrets | None survives export | H04 | CI |
| T-PRIV-02 | Packet capture on idle first boot | Every destination is documented | H04 | Laptop |
| T-PERF-01 | Metrics in section 10 | Within the agreed thresholds | H06 | Reference hardware |

### 9.5 Matrix
Pairwise factors: edition (3), filesystem (Btrfs, ext4), encryption (on, off), disk layout (empty, free space, two disks), network (on, off), Secure Boot (on, off), locale (es, en).
- The two largest factors have three values each, so at least 9 configurations are needed.
- For every edition, always add Btrfs with LUKS and Secure Boot, and the decoy-disk case.
- Fault injection uses QEMU controls: link down, a small virtual disk, and a hard stop at each phase (INFERENCE; not tried).

### 9.6 Runtime basis
Medians of recent passed x86_64 jobs, taken from the last 400 passed jobs that each public API returned ([Fedora](https://openqa.fedoraproject.org/api/v1/jobs?limit=400&state=done&result=passed), [Debian](https://openqa.debian.net/api/v1/jobs?limit=400&state=done&result=passed)). Samples are small and the hosts are unlike ours.

| Upstream job | n | Median |
|---|---|---|
| Debian live install with Calamares | 19 | 20.7 min |
| Debian dual boot with Windows 11, Calamares | 2 | 23.2 min |
| Debian rescue, Xfce | 9 | 4.3 min |
| Fedora default live install in update tests | 8 | 15.8 min |
| Fedora encrypted desktop upgrade | 2 | 25.8 min |
| Fedora GNOME login test | 4 | 34.8 min |

INFERENCE: at roughly one hour per configuration (install, desktop checks, update, recovery), 12 configurations take about 12 VM-hours, or 6 hours with two VMs. Replace this with our own timings after the first run.

### 9.7 Gates

| Moment | Required |
|---|---|
| Every change | Unit, schema, T-SEC-02, T-SEC-03, T-SEC-04, T-PRIV-01 |
| Nightly or weekly | ISO build, T-ISO-01, and T-INS-01 for one rotating edition |
| Release candidate | Full matrix for each announced edition, plus physical tests for every hardware claim |
| Stable | No failure in T-INS-03, any T-FLT, T-REC or T-SEC, or T-UPD-01; then sign by hand |

A failing edition is held back without blocking the others.

## 10. Performance metrics

| Metric | How |
|---|---|
| ISO and installed size | File size; used space after first boot |
| Boot time | `systemd-analyze`, plus time to a usable desktop |
| Install time | Offline and online separately; download time logged apart |
| Idle memory and CPU | Fixed wait after login, fixed session |
| Reliability | Passes over attempts, with the attempt count |

**Setting thresholds without inventing numbers**
1. Measure the plain upstream image with the same desktop on the same machine.
2. Repeat enough runs to see the spread; report median and range.
3. The owner sets an allowed overhead relative to upstream after seeing the data.
4. Later releases fail if the median leaves the previous release's observed range without a recorded reason.
5. Publish minimum requirements only from the smallest configuration that passed T-INS-01.

An external SSD over USB is not comparable with an internal disk. Label those results separately.

## 11. Risks

| Risk | Mitigation |
|---|---|
| Rollback promised but the kernel does not match | T-REC-02, refusal check, clear wording |
| Installer damages another disk | T-INS-03 blocks every release |
| Physical test changes the laptop's boot entries or ESP | Safety rules in 9.2 |
| Signing key lost or stolen | Offline primary, revocation certificate, rehearsed rotation |
| Arch breaks between the ISO and the first update | Test the ISO plus a current `-Syu`; `linux-lts`; news gate |
| `snap-pac` is abandoned upstream | Small hook; zmxOS can own a replacement |
| One maintainer, three bases | Release editions independently; keep the package layer small |
| GitHub changes KVM behaviour | The laptop can run the whole suite |

## 12. Unknowns and what settles them

| Unknown | Test or check |
|---|---|
| Snapper restore works the same on all three layouts | T-REC-01 per edition |
| Size needed for the separate `/boot` | T-UPD-01 and T-UPD-02 with all retained kernels |
| How many kernels Debian autoremove keeps | Inspect a trixie VM after several kernel updates |
| Whether kernel pruning strands older snapshots | T-REC-02 after several kernel updates |
| apt, rpm and pacman accept the same subkey layout | T-SEC-02 |
| Syft reads the rpm and pacman databases correctly | T-SEC-05 |
| Debian enforces the AppArmor user-namespace restriction | T-SEC-01: read the sysctl, run Flatpak and Chromium |
| ISO build fits in 14 GB on GitHub | One trial build |
| Fedora sshd state, root state and kernel-limit override | T-SEC-01 on a clean Fedora 45 VM |
| Engine used by Déjà Dup 45.2 | Inspect it on trixie, or avoid the question with Flathub |
| Which hosts a fresh system contacts | T-PRIV-02 |

## 13. Source gaps
- **Fedora versions:** mdapi reported stale `updates-testing` builds for several packages. Final versions come from [packages.fedoraproject.org](https://packages.fedoraproject.org/), stable column.
- **Blocked or failing:** the FSF licence list, the GPLv2 text, the Commission's CRA guidance PDF, the Arch security tracker and the Snapper changelog.
- **Seen only in search summaries:** the AUR package counts.
- **Not checked:** SELinux policy packages on Arch, Lynis on Fedora and Arch, `borgbackup2` on Fedora and Arch, and the versions in 1Password's own repos.
- **Outside this report:** desktop keyring behaviour, Secure Boot signing of drivers, ISO tooling and hosting cost.

## 14. Decisions for the owner

| # | Decision | Recommendation |
|---|---|---|
| 1 | Close Fedora's open high ports | Yes, with a visible toggle |
| 2 | Offer an ext4 root as well | Yes, labelled "no system rollback" |
| 3 | Build ISOs in GitHub Actions or on the laptop | Actions if a trial build fits, because only those can be attested |
| 4 | Host for ISOs over 2 GiB and for source archives | Open; depends on cost |
| 5 | Licences in section 8, and whether the name is reserved | As proposed |
| 6 | Whether the project will ever take money | Open; it drives the CRA position |
| 7 | Who holds the second offline copy of the signing key | Open |

Already settled: storage layout, first edition, and physical tests from the external SSD.
