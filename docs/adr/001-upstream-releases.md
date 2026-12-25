# ADR 001: Upstream releases and lifecycle

**Status:** Proposed, 2026-12-25. **Requirements:** R01, R11. **Evidence:** [RES-01](../../research/RES-01-upstream-releases.md), [RES-10](../../research/RES-10-security-recovery-qa.md).

## Context
R01 needs exact upstream identification, a coherent Arch update strategy and an EOL policy. In 2027 Debian 14 and two Fedora releases are likely to land during development.

## Decision
| Edition | Target | End of zmxOS support |
|---|---|---|
| Debian | 13 trixie | 2028-08-09, the end of full support, not LTS |
| Fedora | 45; move to 46 if the first Fedora ISO would ship after about May 2027 | Upstream EOL (45: 2027-12-08) |
| Arch | ISO from one dated Arch Linux Archive snapshot; installed systems use normal mirrors | Only the latest ISO and fully updated systems |

- x86_64 at each distro's stock CPU baseline.
- Each build records edition, zmxOS version, upstream release or snapshot, kernel, date and build ID.
- Arch updates are always a full `-Syu`, preceded by unread news and a snapshot. The archive is for recovery only.
- No in-place migration between bases: export the profile and reinstall. Major upgrades are opt-in.
- Release data lives in configuration, not in code.

## Alternatives
| Option | Why not |
|---|---|
| Debian testing | Moving base without the stable security process; loses the reason for this edition |
| Delayed Arch mirror | Hosting cost and late security fixes; Arch asked for immediate updates on 2026-10-21 (CA certificates) |
| Rebuilt or v3-optimised packages | Needs a build farm and a security team |
| ARM64 now | Arch has no official port |

## Consequences
Debian's desktop and GPU stack is older than the others (Plasma 6.3 against 6.8), so shared presets must target the oldest version. Selected backports (kernel, Mesa, firmware together) serve recent hardware.

**Reversibility:** high. **Pending:** official Fedora 46 schedule; Debian 14 release date; edition names ([OPEN_QUESTIONS](../../planning/OPEN_QUESTIONS.md)).
