# Phase 1 evidence: S1, S2, S3

Report: [SPK-01](../../../research/SPK-01-phase1-s1-s3.md). The scripts are throwaway spike code, not product code.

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
