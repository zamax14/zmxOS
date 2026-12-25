# SPK-02: Results of spikes S4 and S5

**Date:** 2026-12-25. **Environment:** Fedora 45 VMs under KVM. **Evidence:** [results/s4-s5](../tests/evidence/phase1/results/s4-s5). VM results from throwaway code; no catalog row changes level.

| Spike | Result | Decision |
|---|---|---|
| S4 | **Pass.** Fedora installs through Calamares and boots with SELinux enforcing and Secure Boot on. The other-disk bug is reproduced without the patch and gone with it | Calamares stays for Fedora; Anaconda fallback not needed now |
| S5 | **Pass.** 10 of 10 unattended GUI installs, 69 to 87 s each | AT-SPI plus real key presses; os-autoinst not needed |

**Build under test:** Calamares 3.4.3 plus upstream commit `201bcb812` (KPMcore 26.12 support), built on Fedora 45, once without and once with [PR 2568](https://codeberg.org/Calamares/calamares/pulls/2568) (commit `4c2c7175`, still open). Fedora itself ships 3.3.14.

## S4: another disk during "erase disk"
The decoy disk had plain ext4, LUKS, LVM and Btrfs partitions, all open and mounted read-only.

| Build | LUKS and LVM on the decoy | Plain and Btrfs | Decoy bytes |
|---|---|---|---|
| Without PR 2568 | **Unmounted and closed** | Still mounted | Identical |
| With PR 2568 | Still open | Still mounted | Identical |

T-INS-03 is therefore a valid test on Fedora: it fails unpatched and passes patched. The bug disrupted open volumes but wrote nothing to them here, because they were read-only. All patched installs, including encrypted ones, succeeded with another LUKS partition present, so #2517 did not appear in this setup.

## S4: does Fedora boot?
| Check | Encrypted | Unencrypted |
|---|---|---|
| Boots alone, Secure Boot on | Yes | Yes |
| SELinux enforcing, denials in that boot | 0 | 0 |
| Created user present | Yes | Yes |
| Another kernel installed afterwards boots | Yes (7.2.11 added to 7.3.11) | Not tested |

Calamares made LUKS2 with Argon2id. Both boots used the shim fallback path, because the test VM had fresh firmware variables.

**Findings**
1. **Use our own Fedora boot step, not Calamares' `sb-shim`.** With a brand name other than `fedora` it fails, because it writes to `EFI/<brand>/`. Named `fedora`, the install finishes but did not boot. Part of that is our image, which leaves the kernel copy in `/boot` to the final step. We did not see a new firmware entry either and did not find out why. Our step writes the wrapper `grub.cfg`, boot entries, firmware entry and SELinux labels.
2. **The Live system and the installed system need the same SELinux policy version.** An older policy on the installer cannot set labels it does not know, and relabelling fails. Build both from one package set.
3. Every install adds another firmware entry with the same name. Remove our own stale entries first.
4. `os-prober` ran and mounted other systems' partitions. Decide whether to disable it, since dual boot is not offered in the MVP.

## S4: interface risks seen
- **Calamares preselected the decoy's LVM volume group** as the target device. No erase option is offered for it, but the user should have to choose a disk on purpose.
- The summary shows encryption only as "LUKS 2" in a small legend. It should say so plainly.
- The keyboard step produced `KEYMAP=custom`, which is invalid, and `systemd-vconsole-setup` failed. The virtual display may be the cause. It is relevant to #2383 and T-INS-02, which stay **untested**.

## S5: driving the installer
- AT-SPI finds every control and works with Calamares running as root, once the accessibility registry is started by the harness. SELinux blocked its automatic start.
- Setting text through AT-SPI does not trigger validation. The harness clicks and types with `xdotool`, then checks the character count.
- The driver stops on any surprise: missing control, wrong disk name, or a summary without the chosen disk.
- Valid batch: 10 of 10, six plain and four encrypted, with the decoy intact each time. An earlier batch of 10 aborted before opening the installer, because it was started as a system service, where the accessibility bus does not run. It is recorded and not counted.
- Pilot runs before that failed on harness and configuration mistakes, not on Calamares defects.

## Limits
- Fedora only. Debian and Arch need the same decoy and boot tests with their own builds.
- Tested from an installed Fedora VM with a virtual display, not from a real Live ISO or a Wayland session.
- "Erase disk" only; manual partitioning, cancellation, power loss and full disks are not covered.
- One of the ten repeated installs was booted; the other nine were checked by installer result and decoy only. The encrypted boot used a separate install.
- Running as root here says nothing about Orca for a normal user (T-INS-06).
- No independent review yet.
