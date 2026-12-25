# Validation and release strategy

**Status:** proposed, 2026-12-25. No test in this file has been run. Source: [RES-10](../research/RES-10-security-recovery-qa.md), adjusted by [ADR 014](../docs/adr/014-qa-strategy.md).

## Where tests run
| Place | Use | Limits |
|---|---|---|
| Hosted CI | Unit, schema, secrets, repository signatures, container and smoke tests | 14 GB disk; nested virtualization is not officially supported |
| Local KVM host | Installs, encryption, upgrades, faults, Secure Boot under OVMF | 14 GB RAM: about two 4 GB VMs. swtpm and xorriso are absent, so tooling runs in a container |
| Reference hybrid laptop | GPU, Wi-Fi, audio, suspend, real Secure Boot | **Only from a dedicated external SSD, never the internal disk, with owner permission for each test** |

## Test matrix
| ID | Test | AC |
|---|---|---|
| T-ISO-01 | Boot Live under UEFI and reach the desktop; safe graphics and rescue entries | B02, E01 |
| T-ISO-02 | Boot with Secure Boot enforced (Debian, Fedora) | B02, F02 |
| T-ISO-03 | Hash, signature and manifest verify; altered ISO is rejected | B03, B04, H03 |
| T-ISO-04 | Rebuild from the same commit and snapshot gives the same package manifest | B01 |
| T-INS-01 | Empty-disk install, reboot, login | C01, C03 |
| T-INS-02 | LUKS2 install and unlock with a non-US keyboard | C02, C03 |
| T-INS-03 | **Decoy disks** (plain, LUKS, LVM, Btrfs), opened, activated and mounted read-only before the install. Afterwards every mapping, volume group and mount is still active **and** the bytes are identical. The test is valid only if it fails on unpatched Calamares 3.4.3 | C02 |
| T-INS-04 | Manual partitioning beside an existing OS; dual boot only if offered | C02 |
| T-INS-05 | Install with no network; online items stay queued | C04 |
| T-INS-06 | Keyboard-only and Orca run through chooser and installer | C03, H05 |
| T-HW-01 | Hardware inventory; no incompatible driver proposed | C05 |
| T-UI-01 | Chooser shows source, licence, size, conflicts and reboot; same plan as the CLI | C06, D07 |
| T-FLT-01 | Cut the network during provisioning | C07 |
| T-FLT-02 | Disk full | C07 |
| T-FLT-03 | Kill the installer or power off at each phase; no false success, provisioning resumes | C07 |
| T-CAT-01 | Schema, cycles, missing variants, name collisions; packages exist upstream | D01, D02 |
| T-CAT-02 | Same input gives the same logical plan | D02 |
| T-CAT-03 | Apply twice changes nothing; preexisting and user-changed items are recognised | D03 |
| T-CAT-04 | Install, detect, verify, update, remove, retry: one tool per method and edition | D04 |
| T-CAT-05 | Preview matches the real result, including removals | D02, D04 |
| T-CAT-06 | With no choice made, nothing optional is installed. Installer and running system show the same entries, warnings and conflicts; an entry added later can be removed there | C06, D07 |
| T-DX-01 | `zmxos doctor` finds seeded faults and leaves the system unchanged; no secret values in its output | H04, H05 |
| T-DX-02 | Identity assistant: preview, existing keys and Git settings kept, one SSH agent per session, hardware key where available | D05, H04 |
| T-DX-03 | SOPS with age: encrypt, decrypt, and a profile export that contains no private key | D05, H04 |
| T-DX-04 | mkcert: separate consent for trust; removal clears system and browser trust | H03, H05 |
| T-RUN-01 | Two versions of Python, Node, Rust and Go per project; PATH correct in terminal and GUI | D06 |
| T-PRF-01 | Export, import on a fresh VM and on another edition; schema migration | D05 |
| T-DE-01 | Session contract per desktop: terminal, network, audio, files, lock, notifications, clipboard, logout | E01 |
| T-DE-02 | Preset applied, user edits kept, reset restores only our layer; scaling, two monitors, screen sharing | E02 |
| T-DE-03 | Full desktop plus Sway: portals, polkit, keyring | E03 |
| T-DE-04 | Broken desktop or driver recovered through the rescue session | E04 |
| T-UPD-01 | Update from the last supported release; user, data and profile intact. For a first release, the baseline is an ISO built from an older snapshot of the same edition | H01 |
| T-UPD-02 | Fedora N to N+1; Debian rehearsal towards 14 | H01 |
| T-UPD-03 | Arch: unread news blocks; no partial-upgrade path | H01 |
| T-UPD-04 | Remove the zmxOS repository; upstream updates still work | D08, H01 |
| T-REC-01 | Broken update; restore the snapshot from Live and boot it. On Arch, also after both kernels were upgraded | H02 |
| T-REC-02 | Restore is refused when no matching kernel exists in `/boot` or in the snapshot copy; an update stops when its snapshot fails | H02 |
| T-REC-03 | Boot the previous kernel or `linux-lts` | H02 |
| T-REC-04 | Back up, wipe, restore on another edition | H02 |
| T-SEC-01 | Security modules, firewall, SSH, open ports and root state | H03, H05 |
| T-SEC-02 | Wrong or expired key rejected; rotation works | H03 |
| T-SEC-03 | Hostile profiles, catalog entries and helper input | D05, H03, H04 |
| T-SEC-04 | Secret scan of ISO, repository, profile and logs | H04 |
| T-SEC-05 | SBOM matches the native package list; licence report | B04 |
| T-PRIV-01 | Redaction on seeded fake secrets | H04 |
| T-PRIV-02 | Packet capture on an idle first boot | H04 |
| T-PERF-01 | Size, boot, install, idle memory and CPU against plain upstream | H06 |
| T-GPU-01 | NVIDIA driver install, MOK, reboot, kernel update | F01, F02 |
| T-GPU-02 | CUDA, ROCm, Vulkan compute with a verified result; fallback visible | F03 |
| T-GPU-03 | 20 suspend cycles; Wi-Fi, Bluetooth, audio after resume | F01 |
| T-AI-01 | Codex, Claude Code, OpenCode, Hermes: version, sandbox and local checks with no credentials | F04 |
| T-AI-02 | What the Hermes installer changes on a clean system | F04 |
| T-AI-03 | Local inference on CPU and GPU with a small open model | F05 |
| T-AI-04 | Inference servers and web interfaces listen on loopback only | F05 |
| T-AI-05 | Imported MCP servers stay disabled until approved | F04, H05 |
| T-AI-06 | Same locked ML environment works on three editions; CPU fallback visible | F03 |
| T-GAM-01 | Steam reaches the login window; 32-bit and 64-bit drivers match; no compute package pulled in | G01, F06 |
| T-GAM-02 | Wine, umu/GE-Proton, Gamescope, GameMode, MangoHud smoke tests | G02 |
| T-CTR-01 | Rootless container and Compose; Docker opt-in; ports on loopback | G03 |
| T-DB-01 | Client and server with generated secret; removal keeps data | G04 |
| T-VM-01 | KVM guest starts | G04 |
| T-APP-01 | Announced apps install, start and register as default when chosen | G05 |
| T-DOC-01 | A person outside the project follows the docs from download to recovery | H07 |

AC-B05 and AC-H07's "CI does not publish stable if a gate fails" are enforced by the gates below.

### Test IDs used by the research
The table above is canonical. Matrices may carry a finer research-local ID, defined in the test section of its report. It counts as evidence for the canonical test in the same row.

| Local IDs | Defined in | Canonical tests |
|---|---|---|
| T-R01-* | RES-01 | T-UPD-01 to 03, T-REC-01, T-REC-03, T-ISO-03 |
| T-RES02-* | RES-02 | T-ISO-01 to 04, T-INS-05 |
| T-RES03-* | RES-03 | T-INS-01 to 06, T-FLT-01 to 03, T-REC-01 |
| RES04-T* | RES-04 | T-DE-01 to 04, T-GPU-01, T-INS-06 |
| T-GPU-*, T-HW-* with a name suffix | RES-05 | T-GPU-01 to 03, T-HW-01, T-ISO-02 |
| S1 to S8 | [PLAN.md](PLAN.md) | Spikes, not release tests |
| T09-* | RES-09 | T-RUN-01, T-CTR-01, T-DB-01, T-VM-01, T-APP-01 |
| RES06-T* | RES-06 | T-CAT-*, T-SEC-03, T-INS-05, T-INS-06 |
| RES08-* | RES-08 | T-GAM-01, T-GAM-02, T-APP-01 |

## Configuration selection
Factors: edition, filesystem (Btrfs, ext4), encryption, disk layout (empty, free space, two disks), network, Secure Boot, locale (es, en).
The two largest three-value factors require at least 9 configurations. Always add, per edition, Btrfs + LUKS2 + Secure Boot (Arch: off) and the decoy-disk case. Expect about 12.

## Gates
| Stage | Must pass |
|---|---|
| Every change | Unit, schema, secrets, hostile input, repository signatures |
| Weekly | ISO build, T-ISO-01, T-INS-01 on a rotating edition; Arch layer against current packages |
| Release candidate | Full matrix for each announced edition; physical tests for each hardware claim |
| Stable | Zero failures in every test of an announced capability; then manual signing. **Never waivable:** T-INS-01 to 05, T-FLT, T-REC, T-SEC, T-UPD-01, and T-UPD-03 on Arch |

A failing edition is held back alone. Any failed gate blocks stable publication.

## Support levels
Follow RESEARCH_GUIDELINES.md. Moving a row above Candidate or Experimental needs a test ID, date, version, commit, command and artefact.
**Certified** also needs update and recovery coverage, plus real hardware when the capability depends on it.

| Claim | Minimum evidence |
|---|---|
| Works in a VM | T-* run recorded |
| GPU, Wi-Fi, suspend, docks | Physical run on a named model |
| ROCm supported | Not reachable now: no officially supported AMD GPU is available |

## Physical test protocol
1. Ask the owner for that specific test and state its effect.
2. Boot from USB; install only to the dedicated external SSD, identified by model and size.
3. Pass T-INS-03 in a VM first. Select the target by serial number, never by device name.
4. Keep the ESP on the external SSD and use the removable-media boot path. **That alone does not protect the firmware:** Calamares and shim's fallback program can both write boot entries. The test build must suppress firmware writes and omit the fallback binary, and this is proven in a VM first.
5. Before and after, save the boot entries, boot order, enrolled keys and Secure Boot revocation level, plus checksums of the internal disk's partition table and ESP. Any difference is a failure and stops physical testing. Disconnect the internal disk where possible.
   Booting any shim, even from a Live USB, may update the revocation level. State this when asking permission.
6. No firmware flashing. Enrolling a Secure Boot key changes machine state, so it needs its own explicit approval and removal steps.
7. Store sanitized output only: no serials, addresses or names.

## Performance
Measure plain upstream with the same desktop on the same machine first. The owner sets the allowed overhead after seeing the data. No threshold is set today.

## Publication
Build, test, SBOM and licence report, source archive, checksums, offline signature, upload, verify the download, release notes with limits and end of support. Builds that are not releases are labelled experimental.
