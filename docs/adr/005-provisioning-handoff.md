# ADR 005: Optional software at first boot and first login

**Status:** Proposed. **Requirements:** R02, R04, R06. **Tests:** T-INS-05, T-FLT-01 to 03. **Evidence:** [RES-03](../../research/RES-03-installer-rescue.md), [RES-02](../../research/RES-02-iso-build-boot.md).

## Decision
1. **Installer:** copy an offline base image without a desktop, then the image layer of the chosen desktop. The Plasma layer is on the ISO. How GNOME is delivered (a second layer, or a download before first login) is decided in spike S8; Plasma is never installed underneath it. Write an allow-listed selection file. Include only what is needed to boot or get online.
2. **First boot:** a root service applies the system-scope plan with visible progress, retry and "skip for now".
3. **First login:** a user service applies user-scope tools. It refuses to run as root.

The user selects and reviews everything before installation, so R02's review step is preserved; only execution moves.

## Alternatives
Running the engine in the target chroot would finish before the first reboot, but a failed download can abort the whole installation, services cannot be verified, and user tools have no real session.

## Consequences
The first desktop may look unfinished, so status must be clear and the base must be usable alone. Kernel drivers may need one more reboot. State lives in our own file, not `ConditionFirstBoot`.

**Pending:** S8. If it fails, the first ISO offers Plasma and Sway only, and GNOME stays available through the shared layer on stock installs.

**Reversibility:** high; the same engine can run against a target root.
