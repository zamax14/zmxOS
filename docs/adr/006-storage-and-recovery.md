# ADR 006: Storage layout and rollback

**Status:** Accepted for layout and restore (S3 passed 2026-12-25, [SPK-01](../../research/SPK-01-phase1-s1-s3.md)); encryption still needs T-INS-02. **Requirements:** R02, R11. **Gate:** spike S3. **Evidence:** [RES-03](../../research/RES-03-installer-rescue.md), [RES-10](../../research/RES-10-security-recovery-qa.md).

## Decision
| Item | Choice |
|---|---|
| Partitioning | GPT, UEFI, 1 GiB ESP, separate unencrypted ext4 `/boot` |
| Encryption | Optional LUKS2 root, unlocked in the initramfs; recommended for laptops |
| Default root | Btrfs with separate subvolumes for home, logs, cache, databases and container data. The package database stays on root |
| Snapshots | Snapper with native package hooks; restore from the Live ISO |
| ext4 root | Offered, labelled "no system rollback": previous kernel plus backup |
| Swap | zram, optional swap file |
| Backup | Restic with Déjà Dup; Borg with Vorta as the alternative |

**Recovery rules.** Root snapshots exclude `/boot` and the ESP, so:
1. **Order on all bases:** copy `/boot` into root, then snapshot, then upgrade, then copy again so boot and timer snapshots are current. Arch replaces kernels in place, including `linux-lts`, so an older snapshot usually matches only its own copy.
2. **Restore** looks for a kernel whose modules exist in the snapshot: first in `/boot`, then in the snapshot's own copy, which it writes back. It refuses only when neither exists.
3. Restore also regenerates the initramfs when needed and makes the matching kernel the default boot entry.
4. Kernel cleanup must not strand a retained snapshot. If it does, that snapshot is marked "files only, not bootable".
5. If the snapshot before an update fails (for example, no space), the zmxOS update stops and says why. The user can continue only by an explicit choice.
6. A rescue command, `zmxos-bootfix`, reinstalls the bootloader and initramfs from Live. It shows its commands first and changes one confirmed target.

7. `/.snapshots` is a top-level subvolume, and restore runs in a private mount namespace.

`linux-lts` is always installed on Arch. It protects against a bad kernel update; it does not make old snapshots bootable.

**Rollback never covers** home, databases, `/boot`, firmware, disk failure or data an application already migrated. Snapshots are not backups, and the interface says so.

**Encryption blocker.** RES-03 found an open Calamares report (#2383) that the unlock prompt stays on the US keyboard layout. A user with a Spanish layout could be locked out. Encryption is not offered on an edition until T-INS-02 passes there with a non-US layout.

## Alternatives
| Option | Why not |
|---|---|
| Encrypted `/boot` unlocked by GRUB | GRUB 2.12 in Debian and Fedora limits LUKS2 key derivation |
| Bootable snapshots | grub-btrfs is only packaged in Arch; Fedora's feature missed F45. Revisit at F46 |
| Timeshift as default | Btrfs mode imposes a layout; Fedora is not fully supported |
| LVM with Boom | Fedora only among the three |
| Hibernation, TPM unlock | Blocked or fragile with Secure Boot and rolling updates; deferred |

## Consequences
Someone with physical access can alter an unencrypted initramfs. This is documented; signed unified kernel images are the later fix.

**Reversibility:** low once users install. That is why S3 must pass before any layout is published.
