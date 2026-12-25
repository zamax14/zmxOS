# ADR 003: Native ISO builder per base

**Status:** Proposed. **Requirements:** R02, R13. **Gate:** spike S6. **Evidence:** [RES-02](../../research/RES-02-iso-build-boot.md).

## Decision
- Debian: **live-build**. Fedora: **kiwi-ng** with pinned upstream descriptions. Arch: **archiso**.
- Shared across the three: package manifest, branding, boot-menu entries, tests, SBOM and release job.
- Keep each upstream's live filesystem and initramfs.
- UEFI is the supported mode; BIOS is best effort until tested.
- Secure Boot: Debian and Fedora reuse the unmodified signed shim, GRUB and kernel. The Arch ISO ships without Secure Boot in the MVP and says so.
- Promise functional reproducibility: same commit and snapshot give the same package set and manifest. Bit-for-bit is a goal, not a promise.
- Working budget: 5 GB per ISO, to be replaced by measurements. Debian's own KDE live image is already 4.21 GB.

## Alternatives
| Option | Why not now |
|---|---|
| mkosi for all | Its live-ISO support is new (27.1) and installer integration would be ours |
| kiwi for all | Not packaged in trixie or Arch; would bypass live-boot and the archiso hooks. Best fallback |
| Own Microsoft-signed shim | Needs a legal entity, hardware-held keys and a permanent security duty |

## Consequences
Three small build configurations to maintain, each on a path its upstream exercises. GRUB cannot be rebuilt or extended. live-build must run with Secure Boot set to `enable`, because its default falls back silently to unsigned. GPL source for every published ISO must stay available.

**Reversibility:** medium; the shared manifest must stay tool-neutral. **Pending:** GitHub runner disk limits, Fedora shim signature set, trixie 13.8 reproducibility.
