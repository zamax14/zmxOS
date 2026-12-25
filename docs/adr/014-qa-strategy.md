# ADR 014: QA harness and gates

**Status:** Accepted (S5 passed 2026-12-25, [SPK-02](../../research/SPK-02-phase1-s4-s5.md)). **Requirements:** R13, R14. **Gate:** spike S5. **Evidence:** [RES-10](../../research/RES-10-security-recovery-qa.md), [RES-03](../../research/RES-03-installer-rescue.md).

## Decision
- **pytest driving QEMU** over QMP and serial, with testinfra for state checks. Test tooling runs in a container, so nothing is installed on the host.
- Decoy disks compared byte by byte, plus fault injection: network cut, full disk, killed installer, power loss.
- Risk-based and pairwise selection instead of the full product. Matrix and gates: [VALIDATION.md](../../planning/VALIDATION.md).
- Hosted CI runs unit, schema, security and smoke tests. The local KVM machine runs full installs. Physical claims need physical tests.
- A failing edition is held back without blocking the others.

## Coordinator note
RES-03 recommended openQA because Calamares has no unattended mode. RES-10 found its recommended 8 GB per worker too heavy for a 14 GB host. We start with pytest and QEMU. S5 settled the driver: AT-SPI to find controls and check state, real key presses to type. os-autoinst is not needed.

## Consequences
We write a small harness instead of operating a service. Upstream Debian and Fedora openQA suites serve as reference scenarios.

**Reversibility:** high; scenarios are described by T-* ID, not by tool.
