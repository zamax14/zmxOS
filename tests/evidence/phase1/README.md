# Phase 1 evidence: S1 to S5

Reports: [SPK-01](../../../research/SPK-01-phase1-s1-s3.md), [SPK-02](../../../research/SPK-02-phase1-s4-s5.md). The scripts are throwaway spike code, not product code.

- `results/`: `s1-*` and `s2-*` as JSON lines, `s3-*` as logs. `s3-fedora.log` includes failed boots caused by the harness not draining the serial console.
- `scripts/check_s2.py` recomputes the S2 verdict from the results.

**Reproduce:** put `scripts/` in a `bin/` directory next to `img/{debian,fedora,arch,mise}` holding the files below, then
`python3 vm.py up deb debian --disk 24 --mem 3072`, `./go_s2.sh deb debian`, `./go_s1.sh deb debian`, `./go_s3b.sh deb` and
`python3 s3cycle.py debian deb`. Same for `fed fedora` and `arch arch`. The scripts only use virtual disks. Mirrors move, so versions will differ.

| File | SHA-256 |
|---|---|
| debian-13-genericcloud-amd64.qcow2 | `439392024a2d372cd83d32f115196f3eec70436ae98a5d3adbf3f9232b1b4369` |
| Fedora-Cloud-Base-Generic-45-1.4.x86_64.qcow2 | `50bdc5e70f6a24f540932d15411c1c6ae9fcfa40fb990d876d83c5cc823b2ad0` |
| Arch-Linux-x86_64-cloudimg-20261215.640028.qcow2 | `3de1de012f79d1a1f7b06be245563f37074f02502361016419e3dcb35e64cb29` |
| mise-v2026.12.18-linux-x64 | `a893a2fe6f59886986587b6aaa982cd0d7f978eba68b30a5e0959ad564183438` |

## S4 and S5
- `results/s4-s5/`: `repeat-10.txt` is the counted batch, `repeat-invalid-first-batch.txt` the discarded one; `unpatched/`, `plain/` and `luks/` hold the decoy state before and after.
- `scripts/calamares/` is the installer configuration, `s4_build.sh` and `s4_image.sh` build it, `s4_run.sh` runs one install, `drive.py` drives the window, `shim.sh` tries the stock shim mode.
- Sources: Calamares tag `v3.4.3` with commit `201bcb812`; `2568.patch` SHA-256 `21f7b9c011c9caa5a51f5f913db3cf83a80d78763f181eafe2fff882c3597a9b`. Pack both trees as `base.tar` and `fix.tar`.
- `s4_run.sh` erases the 14 GiB disk of the VM it runs in and refuses to run outside KVM. All passwords in the scripts are test values.
