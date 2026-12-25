# ADR 004: Pinned, patched Calamares

**Status:** Proposed; S4 and S5 passed on Fedora 2026-12-25 ([SPK-02](../../research/SPK-02-phase1-s4-s5.md)). T-INS-02, and T-INS-03 on Debian and Arch, still pending. **Requirements:** R02, R12. **Gate:** spikes S4 and S5. **Evidence:** [RES-03](../../research/RES-03-installer-rescue.md).

## Decision
Use Calamares on all editions, limited to locale, keyboard, disk, user, base image and bootloader. Build one pinned version (3.4.3 plus reviewed patches) per edition.

- **Release blocker:** 3.4.3 unmounts and closes LUKS and LVM volumes on other disks when erasing one. The fix, [PR 2568](https://codeberg.org/Calamares/calamares/pulls/2568), was still open on 2026-12-25 (checked by the coordinator). No ISO ships without it and a passing decoy-disk test (T-INS-03), which must first be shown to fail on the unpatched build.
- **Release conditions**, all open upstream on 2026-12-25: [#2383](https://codeberg.org/Calamares/calamares/issues/2383) unlock prompt ignores the chosen keyboard; [#2517](https://codeberg.org/Calamares/calamares/issues/2517) install fails when another LUKS partition exists; [#2426](https://codeberg.org/Calamares/calamares/issues/2426) crash while creating LUKS partitions; [#2389](https://codeberg.org/Calamares/calamares/issues/2389) failure on non-UTF-8 firmware entries. Each needs a fix, or a tested restriction stated in the release notes.
- Cancel is disabled once disk changes start. Before that point it leaves every disk untouched.
- MVP modes: "erase disk" and "manual". "Alongside", "replace" and NTFS resize stay hidden until tested.
- Final confirmation is always on. No partitioning choice is preselected.
- **From S4:** the target disk must be chosen explicitly, because Calamares may preselect a volume on another disk. Fedora uses a zmxOS boot step instead of `sb-shim`. The Live and installed systems share one SELinux policy version.
- The catalog never passes through Calamares' package modules (ADR 005, ADR 010).
- Never enable the option that dumps global storage: it holds the obfuscated disk passphrase.

## Alternatives
| Option | Why not |
|---|---|
| Own partitioner | We would own all data-loss risk |
| Native installer per base | Best upstream fit but three experiences. Kept as the **fallback for a single edition** if S4 fails |
| Agama, Readymade, subiquity, distinst | Tied to one family or not mature enough |
| systemd-sysinstall | Needs systemd 261+, absent in trixie. Watch |

## Consequences
We carry patches for an upstream with roughly two main contributors. Accessibility is weak: Tab navigation on the Users page and Orca are open bugs, so a keyboard-only claim is blocked until fixed. Patched builds require publishing the source (GPL-3.0-or-later).

**Reversibility:** medium. **Pending:** boot-prompt keyboard layout (#2383); Arch and Fedora 45 updates ship KPMcore 26.12, whose support landed after Calamares 3.4.3; whether "alongside" and "replace" can be hidden by configuration alone; Fedora `sb-shim` layout and SELinux labels; BitLocker behaviour.
