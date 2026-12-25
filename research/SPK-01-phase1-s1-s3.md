# SPK-01: Results of spikes S1, S2 and S3

**Date:** 2026-12-25. **Environment:** disposable KVM/QEMU 10.2.1 VMs, OVMF, Secure Boot off. **Evidence:** [tests/evidence/phase1](../tests/evidence/phase1/README.md).
These are VM results from throwaway code. They support design decisions; they do not raise any catalog row to Supported.

| Spike | Result | Decision |
|---|---|---|
| S1 | **Own adapters.** mise fails the preview, removal and ownership conditions | ADR 007 accepted; mise stays for user-scope tools |
| S2 | **Pass.** 94 of 94 previews exact, zero unreported removals | ADR 007 accepted |
| S3 | **Pass on three bases**, both kernels on Arch | ADR 006 accepted; encryption still blocked by T-INS-02 |

## Images
| Base | Image | Integrity check |
|---|---|---|
| Debian 13.8 | genericcloud, `trixie/latest` | SHA-512 list over HTTPS |
| Fedora 45 | Cloud Base Generic 45-1.4 | SHA-256 list with a good Fedora 45 signature |
| Arch | cloudimg 20261215.640028 | SHA-256 over HTTPS; signature **not** checked (key not available) |
| mise | 2026.12.18 linux-x64, 241 MB | SHA-256 over HTTPS; signature **not** checked |

## S2: native previews
Each case ran in a fresh overlay chroot of the VM: preview, apply for real, compare the package database before and after.

| Base | Cases | Exact | Installs that removed something | Refused, as the preview said |
|---|---|---|---|---|
| Debian | 31 (28 installs, 3 removals) | 31 | 8 | 1 (`sysvinit-core`) |
| Fedora | 31 (28 installs, 3 removals) | 31 | 5 | 0 |
| Arch | 32 (29 installs, 3 removals) | 32 | 11 | 1 (removing `python`) |

- **pacman print mode hides conflict removals.** In all 11 Arch cases it omitted the removed package. The adapter's own check of conflicts, provides and replaces found every one. This check is mandatory.
- Arch previews included the pending full upgrade of a 10-day-old image and were still exact.
- Applying an accepted conflict on pacman needed `--ask 4`, which its manual does not document. Phase 2 must pin this with a test or use another route.
- **`dnf5 -y` imports the repository key on first use** without it appearing in the package preview. The engine must show key imports itself.
- `dnf5` removals also take dependents, so the preview must allow erasing for removals too. The first version of the adapter did not, and wrongly refused.
- Previews took at most 11.0 s (Arch, with database sync), 7.8 s (Debian) and 1.3 s (Fedora).

## S1: own adapters or mise bootstrap
Same 10 tools per base, `jq` already installed by the user, with and without a package conflict.

| Question | Own adapters | mise 2026.12.18 |
|---|---|---|
| Preview | Full transaction (41 to 124 additions, and removals) | Requested packages only |
| Debian removes `systemd-timesyncd` for `chrony` | Shown | Applied, **not shown** |
| Conflict on Fedora and Arch | Shown, then applied | Whole batch fails, nothing installed |
| Run again | No changes | No changes |
| Uninstall on Fedora | Works | **Not supported**: warns, exits 0, leaves everything |
| Uninstall on Debian and Arch | Works | Works, but leaves dependencies |
| The user's own `jq` | Kept | Removed when declared absent; mise keeps no record of prior ownership |

mise would still need our dependency preview, conflict check, ledger and Fedora removal, so it saves little code. The throwaway adapters for the three managers are 188 lines.

**Findings for the ledger**
1. Compute ownership from the real inventory before the run. My first harness used the declared list and would have removed Fedora's preinstalled `podman`.
2. Uninstalling does not bring back what a conflict removed (`docker`, `systemd-timesyncd`). Record it and offer to reinstall it.
3. On Debian, plain removal left 115 dependencies. Intersecting native `autoremove` with the ledger reduced that and kept an orphan the user already had. About 50 packages stayed, many from the PostgreSQL set.

**Delivery of mise:** the same upstream binary ran on all three bases, so a hash-pinned binary works. Whether zmxOS repackages it belongs to S7.

## S3: encrypted Btrfs with Snapper restore
Layout: 1 GiB ESP, 1.5 GiB ext4 `/boot`, LUKS2 with Argon2id, Btrfs with `@`, `@home`, `@log`, `@cache`, `@snapshots`, GRUB. Sequence: boot, upgrade through native hooks, leave no old kernel in `/boot`, boot again, restore from another system, boot.

| Base | Before | After upgrade | Restore without the `/boot` copy | Restore with the copy |
|---|---|---|---|---|
| Debian | 6.12.94 | 6.12.117 | Refused | Boots 6.12.94 |
| Fedora | 7.2.11 | 7.3.11 | Refused | Boots 7.2.11, SELinux enforcing |
| Arch | lts 6.18.64, linux 7.3.5 | lts 6.18.71, linux 7.3.11 | Refused | Boots both old kernels |

Root went back, `/home` kept its newer content, root was writable, no unit failed in the post-restore check, and the package databases were consistent.

**Findings**
1. The `/boot` copy is what makes the restore possible, on every base and not only on Arch.
2. Copy after each transaction as well as before. Snapshots made at boot or on a timer do not run the package hook, so they can carry an outdated copy.
3. `/.snapshots` must be a top-level subvolume. Nested, it moves away with the replaced root.
4. Run the restore in a private mount namespace. Otherwise services inherit the mounts and the LUKS volume cannot be closed.
5. On Arch, GRUB chose the LTS kernel by default. The restore must set the default explicitly.
6. With one or two kernels `/boot` used under 100 MB. This does not settle its final size.

## Limits
- S2 and S1 ran in chroots: package sets are real, service start is not covered.
- The Fedora preview and `dnf5` share the same solver, so agreement there is expected.
- S3 used scripted installs, not Calamares; the passphrase was typed on a US serial console. #2383 (non-US keyboard) is **untested**.
- Not covered: Secure Boot, power loss during a restore, a full disk, vendor repositories, Flatpak, physical hardware.
- "Restore from Live" was run from the builder VM, not from a real Live ISO.
- No second person or agent has reviewed these results.
