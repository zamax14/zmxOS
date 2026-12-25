# RES-02: ISO build, boot, live media, reproducibility, CI and hosting

| Field | Value |
|---|---|
| Research ID | RES-02 |
| Scope | R02 (media), R13, gate B, AC-H06: build tools, boot, Secure Boot, live session, offline payload, reproducibility, CI, hosting, ISO-level signing |
| Date / access date of every source | 2026-12-25 |
| Status | Research complete with listed gaps; proposals are not approved ADRs. **Nothing was tested or built** |
| Upstreams evaluated | Debian 13.8 (trixie); Fedora 45 (compose 1.4); Arch ISO 2026.12.01 and repos of 2026-12-25 |
| Architecture | x86_64 |
| Requirements | R01, R02, R05, R12, R13, R14 (partial) |
| Acceptance criteria | AC-A03, AC-B01, AC-B02, AC-B03, AC-B04, AC-C01, AC-C04, AC-H03, AC-H06, AC-H07 |
| Catalog | Energy and hardware (firmware, microcode); Driver and firmware |
| Matrix | `compatibility/RES-02.csv` |

Labels: **DOC** documented by a primary source; **META** seen in package metadata, configuration or file listings; **INFERENCE** our reasoning; **UNKNOWN** not established.

## 1. Context decided by the owner or coordinator

- The shared catalog and engine come first, on installed VMs. ISOs follow one at a time, **Debian first**.
- The **Arch ISO ships without Secure Boot support in the MVP**.
- **Legacy BIOS is best effort**, not a supported mode.

## 2. Executive summary

1. Use three native builders behind one shared manifest: live-build (Debian), kiwi-ng (Fedora), archiso (Arch). Share package lists, branding, manifest format, tests and the release job, not the ISO assembler.
2. Fedora 45 builds all its Live media with kiwi, including Workstation. Lorax still builds the installer boot media.
3. Debian and Fedora can probably support Secure Boot by reusing unmodified signed shim, GRUB and kernel. Arch has only an unsigned shim.
4. Microsoft's 2011 UEFI CA expired on 2026-06-27. Existing signatures keep working; new shims get only the 2023 signature.
5. All three upstreams still carry both UEFI and BIOS boot paths.
6. GitHub Releases cannot hold a typical desktop ISO as one file (under 2 GiB per file). Cloudflare R2 is the proposed ISO host.
7. Promise functional reproducibility from pinned snapshots, not bit-for-bit identity.

## 3. Build tooling

| Tool | Version and status | Assessment |
|---|---|---|
| live-build | trixie 1:20250505+deb13u1; forky/sid 1:20250814 (META, [1]) | **Chosen for Debian**; used for the official live images (META, [2]) |
| live-wrapper | Last in buster, 0.8 (META) | Reject |
| debos | Upstream 1.1.8, 2026-11-03; trixie 1.1.5; backports 1.1.8 (META) | Disk images; no live ISO path found (INFERENCE) |
| mmdebstrap | trixie 1.5.7; sid 1.7.0 (META) | Rootfs only |
| simple-cdd | trixie 0.6.9; forky 0.6.10 (META) | Custom installer media, not a graphical live desktop (INFERENCE) |
| FAI | trixie 6.4.3; forky 6.6 (META) | Fleet deployment; poor fit (INFERENCE) |
| kiwi-ng | Upstream 11.1.31, 2026-12-08; Fedora 45 11.1.1 (META) | **Chosen for Fedora** |
| lorax | F45 45.4; upstream 46.4, 2026-12-15 (META) | F45 installer boot media only |
| image-builder / osbuild | Upstream 93.0.0 (2026-12-15) / 199 (2026-12-16); F45 87.0.0 / 198 (META) | F45 uses it for Atomic installers and Minimal; watch |
| livecd-tools | Last release 31.0, 2022-06-15 (META) | Reject |
| archiso | v92, 2026-10-31 (META) | **Chosen for Arch** |
| mkosi | v27.1, 2026-09-28; trixie 25.3 (META) | Watch |

**Debian evidence.** The 13.8 KDE build log runs `lb config` with `--distribution trixie --debian-installer live --archive-areas main non-free-firmware --source true`. It also installs shim-signed 1.51~1+deb13u1+16.1-2~deb13u1 (META, [2]).

**Fedora evidence.** Branch `f45` of the compose configuration [3] sets `buildinstall_method = 'lorax'` and has a `kiwibuild` section covering `Workstation-Live`, `KDE-Desktop-Live` and the spins. Descriptions come from `releng/kiwi-descriptions`, branch `f45` [4], under GPLv3 or later (META). Some secondary summaries still name livemedia-creator; the configuration contradicts them. The move of boot media from lorax to image-builder targets **Fedora 46** and adds about 150-200 MiB [5] (DOC).

**archiso evidence.** Since v89 `mkarchiso` runs as a regular user through `unshare`; v91 warns when it runs as root through sudo. Building is supported only on Arch Linux [6][7] (DOC).

**mkosi evidence.** `ElTorito=` appears in v27.1 and not in v27. It adds a boot catalog to a GPT disk image, needs systemd-repart 261 or later, and is incompatible with BIOS GRUB [8] (DOC). `Snapshot=` supports Debian, Fedora and Arch. The output is a bootable disk image, not a classic live ISO, so installer integration would be ours (INFERENCE).

### One common tool or three native tools

| Criterion | kiwi for all | mkosi for all | Three native |
|---|---|---|---|
| Used for official live media | Fedora | None found | All three |
| Live ISO evidence | Upstream live-disk build tests for Debian, Fedora and Ubuntu [9]; Arch test directory exists, live coverage UNKNOWN (META) | New in 27.1 | Production use |
| Builder packaging | In forky, not trixie; absent from Arch repos; AUR copy dates from 2021 (META) | Packaged in all; trixie version predates `ElTorito=` | Native |
| Live boot on Debian and Arch | dracut path, unlike upstream (INFERENCE) | systemd path (INFERENCE) | Upstream default |
| Our maintenance | One schema, two unusual ports | One schema, new live design | Three small configurations |

**Recommendation:** three native tools. Each edition then inherits a boot path its upstream exercises. kiwi is the fallback if native configurations prove costly. A tool-neutral manifest keeps the choice reversible.

## 4. Boot

| | UEFI | Legacy BIOS |
|---|---|---|
| Debian 13.8 live | `/EFI/boot/bootx64.efi` and `grubx64.efi` (META, [2]) | `/isolinux` present (META, [2]) |
| Fedora 45 live | GRUB2, `firmware="uefi"` (META, [4]) | Retained: `eficsm` is not set and defaults to enabled [10]; the GRUB template has a non-EFI branch (META) |
| Arch | `uefi.systemd-boot` (META, [11]) | `bios.syslinux` (META, [11]) |

- Fedora still treats BIOS as release-blocking for the main images. Coverage shrank on 2025-08-27 and 2026-09-16: in BIOS mode only SATA/NVMe and completely empty drives must work [12] (DOC).
- No approved Fedora 45 or 46 change removing BIOS was found. That is absence of evidence, not a guarantee.
- zmxOS position: UEFI is the target; BIOS is **best effort**. Release notes must say so.

### Ventoy

- Fedora 45 pre-release live ISOs failed under Ventoy 1.1.17 because dracut never found the root device. Ventoy 1.1.18 lists a fix, but a later user report is mixed [13] (DOC, user reports). Current release: 1.1.19, 2026-12-04 (META).
- Ventoy's documented default policy is to bypass Secure Boot, and 1.1.13 or later needs a new key enrolled [14] (DOC). A successful Ventoy boot is not Secure Boot evidence.
- Supported method: direct write to USB. Ventoy: best effort.

## 5. Secure Boot

| | Signed pieces | Reuse |
|---|---|---|
| Debian | shim by Microsoft; GRUB, kernel, systemd-boot and fwupd by Debian [15] (DOC) | Unmodified reuse is plausible (INFERENCE) |
| Fedora | shim-x64 16.1-7 (META). Release criteria require booting with Secure Boot enabled [12] (DOC) | Unmodified reuse is plausible (INFERENCE) |
| Arch | `extra/shim` 16.1-1, described as "unsigned EFI binaries" [16] (META) | No signed chain to reuse |

Constraints on reuse:
- No rebuilt GRUB, added modules or modified kernel. Branding stays in `grub.cfg`, themes and userspace (INFERENCE).
- Signed GRUB reads its configuration from vendor paths, so `/EFI/debian` and `/EFI/fedora` must stay (INFERENCE; mkosi documents the same compatibility need [8]).
- live-build's `--uefi-secure-boot` defaults to `auto`, which only **warns** and falls back to unsigned GRUB when signed packages are missing [17] (DOC). Set `enable`.
- DKMS modules need a user-enrolled MOK [15] (DOC).
- Key sizes differ by purpose. Debian advises 2048-bit RSA for a MOK because shim may fail with 4096-bit keys [15]. shim-review demands at least 4096-bit RSA for certificates newly embedded in a shim [18]. RES-10 should test MOK sizes with shim 16.1.

### Arch options

| Option | Effort | Position |
|---|---|---|
| ISO without Secure Boot; optional sbctl 0.18 after install | Low | **MVP** |
| Another distro's signed shim plus our signed GRUB and kernel, MOK enrolled by the user | Medium; we hold a key and sign every kernel | Later, Experimental |
| `preloader-signed` (AUR; 2013 binary) | Low | Reject, obsolete |
| Own Microsoft-signed shim | High and permanent | Defer |

Search summaries say Arch had Secure Boot on its ISO from 2013.07.01 until 2016.06.01. The Arch Wiki itself could not be read, so that history is secondary. The current unsigned state is META.

### Own shim: requirements

From shim-review [18] and Microsoft's requirements v9.0, effective 2025-10-20 [19] (DOC):
- A verifiable legal entity and two security contacts with verified PGP keys.
- A Microsoft Hardware Dev Center account. The review template asks for EV certificate details; Microsoft recommends EV to speed up signing.
- Keys in FIPS 140-2 Level 2 hardware with dual-factor control.
- A reproducible build, SBAT data, GRUB fixes with SBAT generation 5, and an enforced kernel lockdown policy.
- A written justification, including why another distro's shim cannot be reused.
- Accepted shim reviews are exempt from yearly audits if the shim loads only open source boot loaders.

Fees, EV and HSM prices, and Microsoft's turnaround are UNKNOWN. Timing example: a new vendor's request opened on 2026-09-03 and already carries the "accepted" label (META).

### Expiry of the 2011 CA

- Microsoft Corporation UEFI CA 2011 expired on 2026-06-27. Firmware does not enforce these dates, so signed binaries should keep booting, with known buggy firmware as the exception [20] (DOC).
- Since that date new shims are signed only by Microsoft UEFI CA 2023 [18] (DOC).
- Debian's shim 16.1-2 is dual-signed. The wiki planned it for 13.6 [20], and 13.8 carries that version (DOC + META).
- Fedora's 16.1-7 is described by a third-party AUR package as having the 2023 signature (META, secondary). Whether it also has the 2011 signature is UNKNOWN.
- shim 17.0 rc1 appeared on 2026-12-18 (META). A final 17.x will carry only the 2023 signature, so older firmware may refuse it (INFERENCE).
- Some new machines reportedly trust only the 2023 CAs [20] (DOC). Test both directions.

## 6. Live session

| | Debian | Fedora 45 | Arch |
|---|---|---|---|
| Root image | squashfs (META); `lb_config` lists no erofs option [17] | erofs, lzma level 6 (META, [4]) | squashfs with xz; erofs supported [6][11] |
| Initramfs | live-boot 20250815 | dracut-live 111, `dmsquash` | mkinitcpio-archiso 73 |
| Persistence | `persistence` label or file, optional encryption [21] | Overlay, listed in release criteria (secondary summary) | `cow_label=`, `cow_device=` [22] |
| Integrity | dm-verity options in `lb_config` | Media check menu entry | `checksum`, `cms_verify` [22] |
| Safe graphics | UNKNOWN in the official menu; ours to add | "Basic graphics mode", `nomodeset` (META, [4]) | Not verified; ours to add |
| Copy to RAM | `toram` | UNKNOWN | `copytoram`, automatic under conditions [22] |

- Keep each upstream root filesystem format. Unifying them gives users nothing that justifies diverging.
- Defer persistence: R02 asks for live and rescue use, not persistence.
- Proposed common menu: Start, Safe graphics, Rescue, Media check where supported. Rescue can be the same image with another systemd target (INFERENCE).
- Debian's official live ISO includes `non-free-firmware`: iwlwifi, realtek, atheros, mediatek, brcm80211, amd-graphics, nvidia-graphics, intel, SOF and both CPU microcodes (META, `.packages` in [2]). Take firmware only from distro packages and keep licence files. Per-file licence terms were not reviewed (UNKNOWN).

### Hardware enablement on Debian

The official live ISO uses kernel 6.12.117. trixie-backports carries `linux-signed-amd64` 7.3.8, so a signed newer kernel exists there (META). Firmware in the ISO dates from 2025-04-10, which may miss recent hardware (INFERENCE); RES on hardware should decide.

## 7. Online or offline install

| Approach | Mechanism | Trade-off |
|---|---|---|
| **Copy the live root** | Installer unpacks the live image. Calamares 3.3.14 is on Debian live (META) | Offline, one payload; needs cleanup of live-only packages |
| Local package repo | Debian live also carries `/pool` and `/pool-udeb` (META) | Clean install, duplicated content |
| Netinstall | Everything downloaded | Fails the offline base goal |

Recommendation: install the base and one default desktop offline, then profiles and optional tools online and resumably (R02, AC-C04).

### Real ISO sizes (META)

| ISO | Bytes | GB |
|---|---|---|
| Debian 13.8 netinst | 794,820,608 | 0.79 |
| Debian 13.8 live standard | 2,024,095,744 | 2.02 |
| Debian 13.8 live GNOME | 3,821,469,696 | 3.82 |
| Debian 13.8 live KDE | 4,206,968,832 | 4.21 |
| Fedora 45 Everything netinst | 1,261,156,352 | 1.26 |
| Fedora 45 Sway | 2,442,932,224 | 2.44 |
| Fedora 45 Workstation | 2,925,092,864 | 2.93 |
| Fedora 45 Xfce | 3,002,775,552 | 3.00 |
| Fedora 45 COSMIC | 3,256,915,968 | 3.26 |
| Fedora 45 KDE | 3,543,603,200 | 3.54 |
| Arch 2026.12.01 (console) | 1,333,084,160 | 1.33 |

Sources: [2], [23], [24]. Planning budget for AC-H06: 4 GB per desktop ISO, to be replaced by measurements (INFERENCE).

## 8. Reproducibility

| | Pinning source | Image status |
|---|---|---|
| Debian | snapshot.debian.org | bookworm reproducible; trixie **13.2** not, though its squashfs was [25] (DOC, page of 2026-05-18). Fix announced for 13.3. 13.8: UNKNOWN |
| Fedora | Compose or Koji content | kiwi handles `SOURCE_DATE_EPOCH` for erofs (META, 11.1.31; not checked in 11.1.1). Live ISO: UNKNOWN |
| Arch | archive.archlinux.org, dated repos (2026/12/01 responded) | `mkarchiso` exports `SOURCE_DATE_EPOCH` and fixes the erofs UUID (META). Independent verification: UNKNOWN |

- Debian builds from snapshot hit differing `.deb` timestamps, bug #1126000 [26] (DOC, January 2026).
- Fedora's updates repo does not offer dated snapshots like the other two (INFERENCE). Archive the RPMs or exact NEVRAs and hashes per release.

**Proposed contract**

| Level | Promise | Status |
|---|---|---|
| 1 | Same commit and snapshot give the same packages, versions and file manifest | Required |
| 2 | Identical root image hash | Goal |
| 3 | Identical ISO hash | Not promised |

## 9. CI and hosting

| GitHub Actions item | Limit | Effect |
|---|---|---|
| Standard Linux runner, public repos | 4 CPU, 16 GB RAM, 14 GB SSD, free [27] (DOC) | Tight disk; one edition per job |
| Job time | 6 h [28] (DOC) | Probably enough; unmeasured |
| Artifact storage | 500 MB on Free [28]; treatment of public repos unclear | Do not pass ISOs as artifacts |
| Cache | 10 GB per repo [28] (DOC) | Package cache only |
| KVM | Works through a udev rule [29]; nested virtualization "not officially supported" [30] (DOC) | Boot smoke tests, with a fallback |

Build and boot-smoke in one job, then upload to object storage. Use a self-hosted KVM machine for full install tests if hosted KVM is unreliable, and never run fork pull requests on it.

| Hosting | Terms | Position |
|---|---|---|
| GitHub Releases | Under 2 GiB per file; 1,000 assets; no total or bandwidth limit [31] (DOC) | Metadata only |
| Cloudflare R2 | $0.0185/GB-month, up from $0.015; 10 GB free; free egress [32] (DOC) | Primary |
| SourceForge | No size cap stated; rsync advised above 100 MB [33] (DOC) | Mirror after confirming limits |
| archive.org | Help pages disagree: about 500 GB or 50 GB per file (secondary summary) | Archive |
| Torrent | Arch publishes one (META) | Optional |

Cost example: 3 ISOs x 4 GB x 3 releases = 36 GB, 26 GB billable, about $0.48 per month plus requests (INFERENCE from [32]). OSDN-like services were not evaluated.

## 10. Licence and redistribution

- Whoever distributes GPL binaries must provide the complete corresponding source, even for unmodified packages. It may be on another server with clear instructions, must match the version exactly, and must stay available as long as the binary does [34] (DOC).
- Proposed practice (INFERENCE, not legal advice): a source manifest for every release and an archived source bundle for every stable one. Debian builds live media with `--source true`; Fedora publishes SRPMs; Arch has sources.archlinux.org.
- Arch carries the highest risk, because sources can move while an old ISO is still online.
- Descriptions derived from Fedora's kiwi files inherit GPLv3 or later.
- Upstream names and logos need a separate trademark review.

## 11. Signing and provenance

RES-10 owns the policy. ISO-level proposal:
- `SHA256SUMS` with a detached GPG signature. Debian signs checksum files and Arch signs the ISO (META). minisign is simpler but adds a second tool.
- GitHub artifact attestations: Sigstore-backed, public repos included, SLSA v1.0 Build L2, or L3 with an isolated reusable workflow [35] (DOC).
- An SBOM from the final root's package database, for example with syft (not evaluated here).
- Release key offline or in hardware; CI holds no release key.

## 12. Compatibility summary

All entries are candidates. Rows with sources are in `compatibility/RES-02.csv`.

| | Debian 13.8 (first ISO) | Fedora 45 | Arch |
|---|---|---|---|
| Builder | live-build | kiwi-ng | archiso |
| UEFI | Candidate | Candidate | Candidate |
| BIOS | Best effort | Best effort | Best effort |
| Secure Boot, live | Candidate | Candidate | Unsupported in MVP |
| Offline base | Candidate | Candidate | Candidate |
| Pinning | Strong | Weakest | Strong |

## 13. Risks and mitigations

| Risk | Mitigation |
|---|---|
| live-build silently uses unsigned GRUB | `--uefi-secure-boot enable`; CI checks signatures in the ISO |
| A 2023-only shim fails on old PCs | Watch shim updates; test 2011-only, 2023-only and dual firmware |
| Runner disk runs out | Measure first; free space or self-host |
| The three configurations drift | One manifest and one shared boot/install suite |
| Fedora descriptions change each release | Pin a commit; review per release |
| GPL source disappears | Archive it at release time |
| Users read a Ventoy boot as Secure Boot support | State the supported write method |

## 14. Unknowns and proposed tests

None of these has been run.

| Test ID | Unknown | Test and pass condition |
|---|---|---|
| T-RES02-01 | Hosted runner capacity | Build one reference ISO per base; record peak disk, time and size; finish within 14 GB and 6 h |
| T-RES02-02 | UEFI boot | Boot each ISO in OVMF to the desktop |
| T-RES02-03 | BIOS boot | Boot each ISO in SeaBIOS; failures are documented, not blocking |
| T-RES02-04 | Reused Secure Boot chain | OVMF with Microsoft keys, `mokutil --sb-state` enabled; then real hardware |
| T-RES02-05 | Shim signature set | `sbverify --list` on each `shimx64.efi`; list 2011 and 2023 signers |
| T-RES02-06 | Safe graphics | The menu entry reaches a desktop or usable console |
| T-RES02-07 | Offline base | Install with no virtual NIC, reboot and log in |
| T-RES02-08 | Reproducibility | Two builds on different hosts from one snapshot; diffoscope; level 1 holds |
| T-RES02-09 | Hosted KVM reliability | 20 repeated boot smokes; count failures |
| T-RES02-10 | kiwi as common tool | Time-boxed Debian and Arch live build, only if needed |
| T-RES02-11 | Persistence | Write a file, reboot, read it back; only if persistence enters scope |

## 15. Owner decisions still open

1. Open an R2 account with billing, or use only free hosts?
2. Is there a legal entity willing to own a shim long term? Without one, an own shim is ruled out.
3. Who holds the release key and its backup?
4. Is a self-hosted KVM machine available?
5. Accept functional reproducibility as the public promise?

## 16. Source gaps

- The Arch Wiki, Arch GitLab web pages and Fedora kojipkgs answered with bot challenges, which were not bypassed. Arch evidence comes from its GitHub mirror and package metadata; Fedora evidence from the forge's public API and mirrors.
- GitHub's API rate-limited queries, so shim-review timing comes from issue listings.
- Rows marked "secondary summary" come from search results, not the page itself.
- Signatures inside binaries were not inspected.

## 17. Sources (all accessed 2026-12-25)

1. https://sources.debian.org/api/src/live-build/
2. https://cdimage.debian.org/debian-cd/current-live/amd64/iso-hybrid/
3. https://forge.fedoraproject.org/releng/pungi-fedora (branch f45, `fedora.conf`)
4. https://forge.fedoraproject.org/releng/kiwi-descriptions (branch f45)
5. https://fedoraproject.org/wiki/Changes/ModernizeBootISO
6. https://github.com/archlinux/archiso/blob/master/docs/README.profile.rst
7. https://github.com/archlinux/archiso/blob/master/CHANGELOG.rst
8. https://github.com/systemd/mkosi/blob/v27.1/mkosi/resources/man/mkosi.1.md
9. https://github.com/OSInside/kiwi/tree/main/build-tests/x86
10. https://github.com/OSInside/kiwi/blob/v11.1.1/kiwi/schema/kiwi.rnc
11. https://github.com/archlinux/archiso/blob/master/configs/releng/profiledef.sh
12. https://fedoraproject.org/wiki/Basic_Release_Criteria
13. https://discussion.fedoraproject.org/t/how-to-diagnose-fedora-45-kde-live-iso-not-bootable-from-ventoy/200693
14. https://www.ventoy.net/en/doc_secure.html
15. https://wiki.debian.org/SecureBoot
16. https://archlinux.org/packages/extra/any/shim/
17. https://manpages.debian.org/trixie/live-build/lb_config.1.en.html
18. https://github.com/rhboot/shim-review
19. https://techcommunity.microsoft.com/blog/hardware-dev-center/updated-microsoft-uefi-signing-requirements/1062916
20. https://wiki.debian.org/SecureBoot/CAChanges
21. https://manpages.debian.org/trixie/live-boot-doc/live-boot.7.en.html
22. https://github.com/archlinux/mkinitcpio-archiso/blob/master/docs/README.bootparams
23. https://fedoraproject.org/releases.json
24. https://geo.mirror.pkgbuild.com/iso/latest/
25. https://wiki.debian.org/ReproducibleInstalls/LiveImages
26. https://lists.reproducible-builds.org/pipermail/rb-general/2026-January/004002.html
27. https://docs.github.com/en/actions/reference/runners/github-hosted-runners
28. https://docs.github.com/en/actions/reference/limits
29. https://blog.github.com/changelog/2024-04-02-github-actions-hardware-accelerated-android-virtualization-now-available/
30. https://docs.github.com/en/actions/concepts/runners/github-hosted-runners
31. https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
32. https://developers.cloudflare.com/r2/pricing/
33. https://sourceforge.net/p/forge/documentation/Files
34. https://www.gnu.org/licenses/gpl-faq.en.html
35. https://docs.github.com/en/actions/concepts/security/artifact-attestations
