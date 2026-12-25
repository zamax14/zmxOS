# ADR 012: GPU drivers and compute

**Status:** Proposed. **Requirements:** R05, R06, R08. **Tests:** gate F. **Evidence:** [RES-05](../../research/RES-05-hardware-gpu.md), [RES-08](../../research/RES-08-gaming-apps.md).

## Decision
**Drivers**
- Match by PCI ID using NVIDIA's `supported-gpus.json`, plus a small table from branch to package per edition.
- Open kernel modules for Turing and newer. NVK/nouveau in the Live session. The NVIDIA driver is downloaded after consent, never shipped on the ISO.
- Sources: NVIDIA's pinned APT repository on Debian, RPM Fusion on Fedora, official packages on Arch.
- Keep the previous kernel and its working module. Check that the new module exists before a new kernel becomes the default.

- Before enrolling a module-signing key, warn when the root disk is not encrypted: the private key is stored locally and could be stolen. RPM Fusion treats encryption as mandatory here.

**Compute**
- The host carries driver, firmware and permissions. Toolkits live in containers or project environments; host toolkits are opt-in.
- Compute is independent of gaming and of AI tools.
- A check passes only if it names a GPU and verifies a result. CPU fallback is shown as such.
- **ROCm is Experimental** on every edition for consumer GPUs. The override variable is never set by default.

## Coordinator note
RES-04 read a Debian wiki line as "NVIDIA 595+ drops Debian 13". That line is about the `.run` installer. The coordinator checked NVIDIA's `debian13` repository on 2026-12-25 and found `nvidia-open` 620.70.10.

## Alternatives
Debian's packaged 550 driver: old, with open CVEs and build failures on recent kernels. A universal driver: not possible across generations.

## Consequences
- Pascal and older have no **recommended** proprietary option on Debian. Its packaged 550 driver covers Maxwell to Ada but is Experimental, for the reasons above.
- A locally enrolled module key may conflict with new anti-cheat rules; that compatibility is a non-goal for the MVP.
- No officially supported ROCm GPU is available for testing, so AC-F03 stays partial for AMD.

**Reversibility:** high.
