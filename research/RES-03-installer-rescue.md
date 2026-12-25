# RES-03: Installer, storage safety and rescue

| Field | Value |
|---|---|
| Research ID | RES-03 |
| Scope | Installer choice, installer/engine hand-off, storage, disk safety, automated installer testing, Live/rescue tooling, Live accessibility |
| Date | 2026-12-25 (all sources accessed on this date) |
| Status | Desk research complete. **zmxOS has tested nothing.** |
| Requirements | R02, R11 (rescue part); touches R03, R05, R13, R14 |
| Acceptance | Gate C (AC-C01, AC-C04, AC-C07), AC-B02, AC-D07 |
| Catalog | Storage/backup tools (LUKS, Btrfs, GParted, Snapper) |
| Architecture | x86_64 only (working hypothesis) |
| Matrix | `compatibility/RES-03.csv` |

**Versions evaluated:** Debian 13.8, Fedora 45, Arch rolling (2026-12-25); Calamares 3.4.3 and its development branch up to 2026-12-20; Anaconda 45.30 and WebUI 90; archinstall 4.5; Agama v26; Readymade v0.14.1; elementary installer 9.0.0; GRUB 2.12, 2.14 and 2.16; systemd 257 to 263.

**Labels:** DOC = stated by a primary source. META = seen in package or repository metadata. INFERENCE = our reasoning. UNKNOWN = not established. "Debian openQA" results are third-party tests, not zmxOS tests. A bug report is DOC that someone reported it, not proof that it affects zmxOS.

## 1. Executive summary

1. **Use Calamares on all three editions**, limited to disk, locale, user, base image and bootloader. It is the only candidate found with evidence of use across bases. Writing a partitioner is not justified.
2. **Ship one zmxOS-pinned build** (3.4.3 plus reviewed patches). Distro versions differ and Arch has no official package.
3. **Do not ship 3.4.3 unpatched.** According to the author of open PR 2568, erasing one disk also unmounts and closes LUKS and LVM volumes on other disks.
4. **Keep the catalogue out of Calamares' package modules.** Copy an offline base image, write a selection file, and let the common engine apply it.
5. **Storage:** UEFI/GPT, separate unencrypted ext4 `/boot`, LUKS2 root unlocked in the initramfs, Btrfs root with Snapper, zram. Defer hibernation, TPM unlock and encrypted `/boot`.
6. **Accessibility is the weakest area.** Keyboard navigation and Orca support are both open upstream bugs.

## 2. Coordinator decisions recorded here

These were made by the coordinator after this research was first reported. They are not findings.

| ID | Decision | Relation to this research |
|---|---|---|
| CD-1 | pytest plus QEMU is the test harness. A spike decides how to drive the Calamares GUI; os-autoinst is the fallback. | This report recommended openQA. **That was an input and was not adopted.** Evidence kept in section 8. |
| CD-2 | Separate ext4 `/boot` plus Btrfs root with Snapper. Restore is refused when kernel and modules do not match. | Matches the `/boot` proposal. This report had left the root filesystem to the rollback ADR. |
| CD-3 | MVP offers only "erase disk" and "manual" partitioning. | Matches this report. "Replace" and "alongside" are hidden. |

Consequences of CD-2 and CD-3 (INFERENCE):

- Kernels live outside Btrfs snapshots, so a root restore can leave `/boot` newer or older than `/usr/lib/modules`. The refusal rule covers this. The user still needs a route out: boot a kernel that matches, or reinstall one from Live.
- Dual boot in the MVP is only possible through "manual". It has no dedicated flow.
- Bug #2454 ("replace" mishandles a separate `/boot`) and #2534 (filesystem silently ignored in "replace") leave MVP scope. #2526 (LUKS2 in manual partitioning) is fixed in 3.4.3 by PR 2527, merged 2026-09-09; the issue is still open, so verify it.

## 3. Installer comparison

| Candidate | State | Bases | Extension | Unattended | Licence | Verdict |
|---|---|---|---|---|---|---|
| **Calamares** | 3.4.3 (2026-09-10); commits to 2026-12-20; 185 open issues, 20 open PRs [1] META | All three | C++/QML pages; Python or C++ jobs [2] DOC | None [3] DOC | GPL-3.0-or-later core, mixed parts | **Lead** |
| **Anaconda + WebUI** | 45.30 / WebUI 90 META | Fedora in practice; an AUR package exists | WebUI add-ons "planned but not yet implemented" [4] DOC | Kickstart; docs say not on Live [5] DOC | GPL-2 text; WebUI LGPL-2.1 text | Fedora fallback |
| **debian-installer** | 20250803+deb13u8 META | Debian | Preseed, custom commands [6] DOC | Yes DOC | UNKNOWN here | Debian fallback, rescue reference |
| **archinstall** | 4.5 (2026-09) META | Arch | Python library, plugins; text UI | JSON config plus separate credentials file [7] DOC | GPL-3.0-only META | Arch CI baseline |
| **subiquity / ubuntu-desktop-provision** | 26.10, active META | Ubuntu (INFERENCE) | Not examined | Autoinstall, not examined | provision: GPL-3 text | Reject |
| **Agama** | v26 (2026-12-15), active META | SUSE focus [8] DOC | Service API, web UI | Not examined | Not retrieved | Watch |
| **Readymade** | v0.14.1 (2026-05); "work in progress" [9] DOC | Ultramarine, tauOS | `systemd-repart` frontend | UNKNOWN | GPL-3.0-or-later | Reject for MVP |
| **distinst / elementary installer** | elementary 9.0.0 (2026-12-18) META | Pop, elementary | Vala/GTK over distinst | Not examined | LGPL-3 / GPL-3 texts | Reject |
| **os-installer** | README read; release state not retrieved | Any, by scripts [10] DOC | We write every partitioning script | UNKNOWN | Not retrieved | Reject: moves disk risk to us |
| **systemd-sysinstall** | Added v261; API for frontends v262; encrypted root v263 [11] DOC | v261+, so not Debian 13 (257) | `repart.d` definitions, credentials | Yes DOC | LGPL-2.1-or-later (systemd) | Watch post-MVP |
| **Own installer** | n/a | n/a | Total | n/a | Ours | Reject: we own all data-loss risk |

### 3.1 Calamares health

- META: the last 50 commits (2026-03-10 to 2026-12-20) come mainly from Adriaan de Groot (18) and dalto (14), then Kel Modderman (5) and Greg Lamberson (3). Active, but close to a two-person bus factor (INFERENCE).
- DOC: development moved to Codeberg in 2025. The GitHub copy's last release is 3.3.14 (2025-02).
- DOC: 3.4.1 was announced but never tagged. The 3.4 changelog still marks 3.4.3 "unreleased" although the release exists. Release hygiene is uneven.
- DOC: requires Qt 5.15+ or 6.5+ [12]. META: Debian 13's build depends on Qt 6 and libkpmcore12.
- The partition module tracks KPMcore closely. Support for KPMcore 26.12 was merged after 3.4.3, and **Arch already ships 26.12.0**. An unpatched 3.4.3 may therefore not work on Arch (INFERENCE).

### 3.2 Who ships it

- DOC: Debian's official live images contain Calamares [13].
- META: EndeavourOS and CachyOS maintain active forks with December 2026 commits.
- UNKNOWN: a current Fedora-based distro using Calamares. DOC: Ultramarine replaced Anaconda with Readymade, citing a lack of working alternatives for RPM distros [9].

### 3.3 Anaconda WebUI in Fedora 45

- DOC: default on Workstation, KDE and Live Spins. Extended to Atomic images in Fedora 45 [14].
- DOC: derivatives can change branding, configuration, page visibility and browser [4]. They cannot add a page.
- DOC: drop-in `%post` scripts in `/usr/share/anaconda/post-scripts` run after installation, but are "NOT guaranteed to be a stable API". This would be the hand-off hook if Fedora used Anaconda.
- DOC conflict: troubleshooting docs say Kickstart is unsupported on Live. The Fedora 45 WebUI notes list "Kickstart installation support", whose text we did not retrieve. Treat Kickstart on Live as UNKNOWN.

## 4. Compatibility by edition

| Item | Debian 13.8 | Fedora 45 | Arch |
|---|---|---|---|
| Calamares META | 3.3.14-1 (sid 3.4.3-3) | 3.3.14-12 | AUR only, 3.4.2-2 |
| KPMcore META | 24.12.3 | 26.12.0 (updates; 26.08.2 at release) | 26.12.0 |
| GRUB META | 2.12-9+deb13u4 | 2.12-81 | 2.16 |
| cryptsetup META | 2.7.5 | 2.8.8 | 2.8.9 |
| systemd META | 257.13 | 262.3 | 263 |
| btrfs-progs META | 6.14 | 7.1 | 7.3 |
| shim META | signed 1.51~1+deb13u1 | shim-x64 16.1 | shim 16.1; signature status UNKNOWN |
| `packages` backend DOC | `apt` | `dnf5` | `pacman`, the only one with retries |
| Installer evidence | Debian openQA | None found | Derivatives ship it |
| Level | Candidate, strongest | Candidate, highest risk | Candidate |

Several Fedora values come from `updates-testing`.

### 4.1 Debian openQA results

Most recent jobs returned by the public API [15]:

| Suite | Passed | Soft-failed | Failed |
|---|---|---|---|
| trixie | 70 | 0 | 1 |
| sid | 52 | 6 | 3 |
| forky | 50 | 0 | 22 |

- Failure causes were not investigated.
- The trixie job `dualboot_windows11_and_debian_calamares` passed on 2026-10-17, 2026-11-16 and 2026-12-17, and failed on 2026-11-22.
- These run Debian's configuration, not ours. They show the approach is testable.

### 4.2 Fedora is the riskiest edition

- DOC: open bugs report a failed build [16], no install in rawhide because of a KPMcore library change [17], and the 3.4.3 update pending since 2026-09-10 [18].
- DOC: Calamares' `sb-shim` path registers shim through `efibootmgr` and writes `grub.cfg` under `EFI/<id>/` [19]. This may conflict with Fedora's own layout (INFERENCE).
- UNKNOWN: SELinux labels after `unpackfs`. Old issue #1285 reports rsync trouble with `security.selinux` attributes.

## 5. Calamares design

### 5.1 Proposed sequence

- *Show:* welcome, locale, keyboard, partition, users, summary.
- *Exec:* partition, mount, unpackfs, machineid, fstab, locale, keyboard, localecfg, users, networkcfg, hwclock, initramfs module per base, grubcfg, bootloader, `zmxos-handoff`, preservefiles, umount.
- *Show:* finished.

| Base | Initramfs module (exists upstream, DOC) |
|---|---|
| Debian | `initramfscfg`, `initramfs` |
| Fedora | `dracutlukscfg`, `dracut` |
| Arch | `initcpiocfg`, `initcpio` |

**Image copy versus package bootstrap.** Use `unpackfs`: offline and the same on every run (AC-C01, AC-C04). Package bootstrap needs a network or local repository and three code paths. `unpackfs` accepts several images with conditions, which allows optional offline layers later (DOC).

Other relevant modules:

- `contextualprocess` runs commands depending on a stored value, for example the filesystem.
- `shellprocess` runs commands in Live or target. Use the fewest possible.
- Custom jobs in Python need no compilation. Custom pages must be C++ with Widgets or QML [2] DOC.

### 5.2 Catalogue and profile page

| Option | For | Against |
|---|---|---|
| **A. zmxOS chooser before Calamares, sharing the Control Center UI** | One resolver and UI (AC-D07); no C++ plugin; simple profile diff | Two windows, two review screens |
| B. `netinstall` page fed with logical IDs, our job replaces `packages` | No C++ | Tree only: no conflicts, licences or profile diff (INFERENCE) |
| C. Custom C++/QML page | One flow | Rebuilt per base and Calamares version |

Recommend A, with C as fallback if users reject two windows. Do not send distro package names through `netinstall` and `packages`: that bypasses the common engine. The chooser writes nothing to disk; the disk is chosen and confirmed only in Calamares.

### 5.3 Hand-off point

| Aspect | Target chroot | First boot |
|---|---|---|
| Failure | A failing `install` aborts the whole installation [20] DOC | Base already boots |
| Retry | Only pacman has built-in retries DOC | Engine journal, resumable |
| Network loss | Can block completion | Queue stays pending |
| systemd | `systemctl` does not talk to PID 1 in a chroot [21] DOC; units can be enabled, not verified | Full |
| User-scope tools | No real session, keyring or user D-Bus (INFERENCE) | At first login |
| Drivers, DKMS | Must target the installed kernel, not the Live one | Right kernel running; needs a reboot |
| Main risk | False success, half-configured target | System looks unfinished |

**Three stages:**

1. **Chroot:** offline base, one desktop, user, bootloader, and what is needed to boot or get online.
2. **First boot:** a root system service applies the system-scope plan with visible progress and "skip for now".
3. **First login:** a user service applies user-scope tools, never as root.

### 5.4 Implementation traps

- DOC: `shellprocess` times out after 30 seconds by default [22].
- DOC: `preservefiles` with `from: config` dumps global storage and warns it may be sensitive. Global storage holds the obfuscated LUKS passphrase [2]. Never enable it; write an allow-listed selection file.
- DOC: `ConditionFirstBoot` depends on an unpopulated `/etc`. Use our own state file.
- DOC: Debian derivatives using the unmodified GRUB EFI package must set `efiBootloaderId: debian`.
- DOC: Calamares can upload logs to a paste server. Leave it off.
- DOC: a mapped LUKS volume on another disk can add a `crypttab` line that delays every boot (PR 2569, open).
- DOC: `emergency` modules run after a failure. Use this to save logs and unmount.

## 6. Storage

### 6.1 LUKS, GRUB and `/boot`

- DOC: GRUB 2.14 added Argon2 [23]. Debian 13 and Fedora 45 ship 2.12, so Argon2 on encrypted `/boot` is not expected to work there (INFERENCE; Fedora's patches not reviewed).
- DOC: Debian's list of modules for signed GRUB includes `luks2` in 2.12 and 2.14 [24]. An Ubuntu maintainer says Ubuntu will not sign `luks2` and will drop `luks` [25].
- Anecdotal: one user's default-strength Argon2id key failed in GRUB 2.14 until the memory cost was reduced [26].
- DOC: Calamares defaults to `luks1`; `luksGeneration: luks2` changes it [27]. The layout supports `noEncrypt` per partition, which fits an unencrypted `/boot`.
- INFERENCE: unlocking LUKS2 in the initramfs avoids GRUB's limits and allows Argon2id on all three bases.

**Keyboard layout needs our own work.** Issue #2383 is open: with unencrypted `/boot` and encrypted root, the unlock prompt stays on the US layout whatever the user chose. Kicksecure uses workaround scripts. Without a fix, a non-US user can be locked out on first boot. **Treat this as a release blocker for encryption.**

**Residual risk.** With an unencrypted `/boot`, someone with physical access can alter the initramfs, which Secure Boot does not validate in this classic layout [25]. Signed unified kernel images are the later fix.

A closed bug (#2281) described exactly LUKS plus Btrfs plus unencrypted `/boot` failing to boot. Our layout needs a regression test for it.

### 6.2 Options

| Topic | Calamares today | Proposal |
|---|---|---|
| Filesystem | ext4 default; Btrfs subvolumes `@`, `@home`, `@cache`, `@log` DOC | CD-2: Btrfs root, ext4 `/boot` |
| systemd-boot | Supported DOC | Defer; one bootloader family for the MVP |
| ESP | 300 MiB default DOC | 1 GiB, as ArchWiki advises [28] |
| Small existing ESP | Always reused; PR 2553 open | Block below our minimum |
| Swap | None, small, suspend or file DOC | zram; optional swap file (own subvolume on Btrfs, DOC) |
| Hibernation | Resume on encrypted swap incomplete (#2217) | Defer. Kernel lockdown also blocks unencrypted hibernation [29] |
| TPM2 | Not supported; PR 2556 open and excludes GRUB | Post-install, keeping passphrase and recovery key |
| BitLocker | KPMcore has the type; no warning logic found in the file reviewed | Detect, refuse to resize; shrink from Windows with recovery key saved |
| LVM | Several old open crash reports | Hide LVM controls in the MVP |
| BIOS | MBR default; fails above 2 TB (#2571); GRUB may be skipped yet report success (#2460) | UEFI only for the MVP |

zram packages META: Debian `systemd-zram-generator` 1.2.1; Fedora and Arch `zram-generator` 1.2.1. One configuration format works for all three.

### 6.3 Open bugs that shape our tests

Read at source [1] `/issues/<n>` or `/pulls/<n>`.

| Bug | Reported effect | MVP scope | Mitigation |
|---|---|---|---|
| PR 2568 | Closes LUKS/LVM on unrelated disks | **Yes** | Carry patch; two-disk test |
| #2383 | US keyboard at unlock prompt | **Yes** | Own job plus test |
| #2517 | Install fails if another LUKS partition exists | **Yes** | Carry a fix; LUKS USB test |
| #2526 | LUKS2 manual partitioning fails on alignment | Fixed in 3.4.3 (PR 2527); verify | Test manual LUKS2 |
| #2426 | Crash with several LUKS partitions | **Yes** (manual) | Reproduce on our build |
| #2537 | Btrfs kernel copy unreadable by GRUB | Avoided by ext4 `/boot` | Keep a boot test |
| #1662 | Bootloader target may be another disk (MBR) | Reduced by UEFI only | Show target in summary |
| #2533 | Abrupt exit on NTFS resize error | Manual only | No NTFS resize in the MVP |
| #2534, #2454 | "Replace" mode faults | No (CD-3) | Hidden |
| #2460, #2571 | BIOS faults | No if UEFI only | n/a |
| #2389 | Fails on non-UTF-8 firmware boot entries | **Yes** | Reproduce, patch |

## 7. Safety

- Set `prompt-install: true`. The default is `false`, so there is no final "Are you sure?" [30].
- Keep `initialPartitioningChoice: none`, so "erase" is never preselected.
- Cancel during exec is allowed by default. Disable it, or state clearly that the disk has already changed. **Cancellation is not a rollback.**
- Hide "replace" and "alongside" (CD-3). UNKNOWN: whether configuration alone can do this. We saw only a switch for "manual", so a small patch may be needed.
- Show model, size, serial suffix and detected systems for each disk. Mark the Live medium.
- Independent guard in tests: record partition tables, LUKS headers and filesystem UUIDs of every disk before and after. Any change on an unselected disk fails.

## 8. Automated testing

**CD-1 applies:** pytest plus QEMU, with a spike for GUI driving.

| Layer | Tool | Use |
|---|---|---|
| Engine and hand-off | pytest, loop images | Every commit |
| Calamares modules | `loadmodule` and its partition unit tests | Every commit |
| Full GUI install | pytest + QEMU; driver from the spike | Nightly, per edition |
| Upstream baselines | Kickstart, preseed, archinstall JSON | Separate upstream breakage from ours |

Candidates for the GUI spike:

| Driver | For | Against |
|---|---|---|
| AT-SPI: dogtail (upstream 2.1.2; Debian 1.0.0, Fedora 2.0.4) | Also checks labels and focus | Calamares runs as root, where accessibility is reported broken (#1294) |
| KDE's AT-SPI WebDriver (active 2026-12) | Same, Qt-oriented | Packaging not checked |
| QEMU key events plus screen matching | Nothing installed in the guest | Fragile; needs maintained images |
| **os-autoinst (fallback)** | Does the above already; Debian and Fedora package it | Extra stack; no Arch official package |

**Recorded input, not adopted:** openQA was recommended because Debian already runs it against Calamares, including Windows 11 dual boot. Its cost is a server, workers and reference images. If the spike falls back to os-autoinst, Debian's public tests are the natural reference.

Do not write unattended partitioning for Calamares. Requests #508 (2016) and #2229 (2023) remain open, and a custom path would not test what users run.

Fault injection for AC-C07: cut the network, fill the disk, kill the process mid-copy, remove the target, reboot during first-boot provisioning.

## 9. Live and rescue

| Tool (META) | Debian 13 | Fedora 45 | Arch |
|---|---|---|---|
| Orca | 48.1 | 51.0 | 51.2 |
| brltty | 6.7 | 6.9.1 | 6.9.1 |
| espeakup (console speech) | 0.90 | Not found | 0.90 |
| GParted | 1.6.0 | 1.8.1 | 1.8.1 |
| TestDisk | 7.2 | 7.2 | 7.2 |
| ddrescue | 1.29 | 1.30 | 1.30 |
| arch-install-scripts | 28 | 31 | 32 |
| Snapper | 0.10.6 | 0.13.0 | 0.13.2 |
| dislocker | 0.7.3 | 0.7.3 | AUR only |
| os-prober | 1.83 | 1.81 | 1.85 |
| inxi | 3.3.38 | 3.3.41 | 3.3.41 |
| sbctl | Not found | Not found | 0.18 |
| boot-repair | Not found | Not found | AUR only |

Presence in a repository does not prove function. "Not found" means the metadata service returned no package under that name.

**Ship three small commands, not a rescue suite:**

1. `zmxos-logs`: redacted local archive with preview. No upload. Termbin is reported suspended (#2562).
2. `zmxos-chroot`: unlock, mount including subvolumes, wrap `arch-chroot`.
3. `zmxos-bootfix`: guided per-edition reinstall of bootloader and initramfs. It prints commands first and changes one confirmed target. It should also resolve the kernel/module mismatch from CD-2.

All must work offline. References: d-i rescue mode selects a root partition and opens a shell [6]; Anaconda rescue finds and mounts installed systems [5].

### 9.1 Live accessibility

- DOC: Orca with Calamares has been open since 2019 (#1294). One commenter got it working on Qt 6 by starting a D-Bus session for root. This suggests the root session is the cause (INFERENCE).
- DOC: on the Users page, Tab skips the input fields (#2531, 2026-08). Reported on EndeavourOS; the reporter suspects it is general. **Release blocker for a keyboard-only claim.**
- DOC: Calamares starts through `pkexec`; native polkit support is only requested (#2496).
- Anaconda is not a proven alternative: a Fedora 42 thread reports the screen reader not working on installer images [31] (secondary, read through a search summary).
- Boot menu entries needed: high contrast, large scale, speech, basic graphics.

## 10. Licences and trust

- **Calamares:** GPL-3.0-or-later core plus LGPL, BSD, MIT and CC parts. Shipping patched builds requires publishing the corresponding source. Linked plugins should be GPL-compatible (INFERENCE, not legal advice).
- **Others:** taken from licence files; "or later" wording was not checked for Anaconda, distinst, elementary or ubuntu-desktop-provision.
- **Supply chain:** the Calamares signing key changed in 2026. Pin the fingerprint from the release page and verify tarballs. Do not build from the AUR recipe unreviewed.
- **Branding:** replace all distro branding. Trademark review belongs to the licensing area.
- No candidate requires an account or payment to use.

## 11. Risks

| Risk | Level | Mitigation |
|---|---|---|
| Data loss or disruption on another disk | Critical | PR 2568, two-disk comparison test, reduced modes |
| User locked out by keyboard layout at unlock | Critical | Fix #2383; test non-US passphrase per edition |
| Fedora integration cost | High | Early prototype even though Debian ships first; Anaconda as fallback |
| Patch burden, small upstream team | High | Pin, send fixes upstream, cap patches carried |
| Installer not accessible | High | Fix #2531 upstream; Orca test per ISO |
| Snapshot and kernel mismatch | High | CD-2 refusal rule plus `zmxos-bootfix` |
| First-boot provisioning looks like failure | Medium | Usable desktop first, clear status, resume |

## 12. Unknowns and proposed tests

Test IDs are proposals. None has run.

| Test ID | Unknown | Test |
|---|---|---|
| T-RES03-01 | Base install per edition | Empty virtual disk to desktop login |
| T-RES03-02 | Fedora `sb-shim`, SELinux, Secure Boot | Install, reboot, check denials, update kernel, reboot |
| T-RES03-03 | LUKS2/Argon2id with separate `/boot` | Install per edition with a non-US passphrase; covers #2383 and #2281 |
| T-RES03-04 | Unselected disks stay intact | Second disk with mounted LUKS, LVM and Btrfs; compare before and after |
| T-RES03-05 | BitLocker and dual boot | Windows 11 VM with virtual TPM; confirm refusal, then Windows still boots |
| T-RES03-06 | Orca and keyboard-only use | Scripted AT-SPI run plus a human screen-reader user |
| T-RES03-07 | Two-window chooser accepted | Prototype test with five people |
| T-RES03-08 | First-boot resume | Power off at 10 random points; the plan converges |
| T-RES03-09 | GUI driver choice (CD-1) | Same install with AT-SPI and with os-autoinst; compare flakiness over 20 runs |
| T-RES03-10 | Snapshot restore and mismatch refusal | Update kernel, restore older root, confirm refusal and recovery from Live |
| T-RES03-11 | Rescue without network | Break the bootloader, repair from Live offline |
| T-RES03-12 | Failure handling | Fault injection list in section 8 |
| none | Arch Secure Boot path | Belongs to the ISO/boot research |

## 13. Owner decisions still open

1. Carry a patched Calamares, or use native installers per edition (three user experiences)?
2. Is UEFI-only acceptable for the MVP?
3. Accept unencrypted `/boot` with the documented tampering risk?
4. Is a working screen reader a release gate or a declared limitation?
5. Accept optional software being applied at first boot rather than before the first reboot?

CD-3 answers the earlier question on dual boot for the MVP.

## 14. Source gaps

- Debian mailing lists, Debian source file views and Fedora's package sources blocked automated reading. They were not bypassed. **Fedora's GRUB patches and Calamares spec were not reviewed.**
- Repology timed out. GitHub's API was rate-limited, so public feeds and raw files were used.
- GRUB NEWS came from a mirror because Savannah returned an error.
- Not retrieved: licences of Agama, subiquity and os-installer; os-installer releases; the WebUI Kickstart note.
- Early requests used a browser-like User-Agent; later ones used a generic client name.

### Changes from the first returned report

- **Corrected:** initramfs unlocking does *not* by itself give localised keyboards at the prompt. Issue #2383 reports the opposite.
- **Corrected:** Debian 13 does package zram-generator, as `systemd-zram-generator`.
- **Added:** KPMcore 26.12 mismatch on Arch; bugs #2389, #2426 and #2460; systemd 257 on Debian; AUR findings.
- **Superseded:** openQA recommendation (CD-1) and open filesystem choice (CD-2).

## 15. Sources (accessed 2026-12-25)

1. https://codeberg.org/Calamares/calamares (`/releases`, `/issues/<n>`, `/pulls/<n>`)
2. https://codeberg.org/Calamares/calamares/src/branch/calamares/src/modules/README.md
3. https://codeberg.org/Calamares/calamares/issues/2229 and https://codeberg.org/Calamares/calamares/issues/508
4. https://anaconda-installer.readthedocs.io/en/latest/anaconda-webui/docs/customization.html
5. https://anaconda-installer.readthedocs.io/en/latest/user-guide/troubleshooting/common-bugs.html ; https://anaconda-installer.readthedocs.io/en/latest/rescue.html ; https://anaconda-installer.readthedocs.io/en/latest/developer/drop-in-scripts.html
6. https://www.debian.org/releases/trixie/amd64/apb.en.html ; https://www.debian.org/releases/trixie/amd64/ch08s06.en.html
7. https://github.com/archlinux/archinstall
8. https://github.com/agama-project/agama
9. https://github.com/FyraLabs/readymade
10. https://gitlab.gnome.org/p3732/os-installer
11. https://github.com/systemd/systemd/blob/main/NEWS ; https://www.freedesktop.org/software/systemd/man/devel/systemd-sysinstall.html
12. https://codeberg.org/Calamares/calamares/src/branch/calamares/CONTRIBUTING.md
13. https://www.debian.org/CD/live/
14. https://fedoraproject.org/wiki/Changes/Anaconda_WebUI_Fedora_Atomic ; https://anaconda-installer.readthedocs.io/en/latest/release-notes/index.html
15. https://openqa.debian.net/api/v1/jobs?distri=debian-live&version=trixie&latest=1
16. https://bugzilla.redhat.com/show_bug.cgi?id=2433899
17. https://bugzilla.redhat.com/show_bug.cgi?id=2586130
18. https://bugzilla.redhat.com/show_bug.cgi?id=2391084
19. https://codeberg.org/Calamares/calamares/src/branch/calamares/src/modules/bootloader/main.py
20. https://codeberg.org/Calamares/calamares/src/branch/calamares/src/modules/packages/packages.conf
21. https://github.com/systemd/systemd/blob/main/docs/ENVIRONMENT.md
22. https://codeberg.org/Calamares/calamares/src/branch/calamares/src/modules/shellprocess/shellprocess.conf
23. https://github.com/olafhering/grub/blob/master/NEWS (mirror; 2.14 tarball dated 2026-01-14 at https://ftp.gnu.org/gnu/grub/)
24. https://salsa.debian.org/grub-team/grub (`debian/build-efi-images`, tags 2.12-9+deb13u4 and 2.14-5)
25. https://bugs.launchpad.net/bugs/2141233 (2026-02)
26. https://forum.manjaro.org/t/standard-argon2id-keys-dont-work-in-grub-2-14/185711 (2026-02, secondary)
27. https://codeberg.org/Calamares/calamares/src/branch/calamares/src/modules/partition/partition.conf
28. https://wiki.archlinux.org/title/EFI_system_partition
29. https://man7.org/linux/man-pages/man7/kernel_lockdown.7.html
30. https://codeberg.org/Calamares/calamares/src/branch/calamares/settings.conf
31. https://discussion.fedoraproject.org/t/accessibility-feedback-for-f42/153233 (secondary)

Package metadata: `https://sources.debian.org/api/src/<pkg>/`, `https://packages.debian.org/trixie/<pkg>`, `https://mdapi.fedoraproject.org/f45/pkg/<pkg>`, `https://archlinux.org/packages/search/json/?name=<pkg>`, `https://aur.archlinux.org/rpc/v5/info`.
