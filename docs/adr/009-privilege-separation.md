# ADR 009: One-shot validated root helper

**Status:** Proposed. **Requirements:** R04, R09, R12. **Tests:** T-SEC-03, AC-H03. **Evidence:** [RES-06](../../research/RES-06-catalog-provisioning.md), [RES-10](../../research/RES-10-security-recovery-qa.md).

## Decision
A small helper started through `pkexec` with its own polkit action.

- Input is one JSON object: action, **catalog tool IDs**, options, the digest of the logical plan and the digest of the native transaction the user reviewed. No package names, URLs or paths.
- It loads the root-owned catalog, recomputes the plan and simulates the native transaction again. It refuses if the plan differs, or if the transaction contains any removal, replacement or new source the user did not review. A newer version of an approved package is reported, not blocked.
- Standard library only. It reports JSON Lines and exits; nothing runs while idle.
- Authorization is asked every time (`auth_admin`).
- User-scope steps run as the user and refuse UID 0. AI agents are never launched as root.

## Alternatives
| Option | Why not |
|---|---|
| D-Bus service | More code and caller tracking; revisit if progress or concurrency demands it |
| sudo | No per-action description; acceptable as a terminal fallback |
| run0 | Its generic authorization allows any root command, so it is not a boundary |

## Consequences
`pkexec` does not validate arguments, so the helper is security-critical and gets fuzzing plus an independent review.

**Reversibility:** high. **Pending:** RES-06 reports Debian 13's polkit vulnerable to CVE-2026-4897 (minor local denial of service) and Fedora's status for CVE-2026-85498 unknown. Recheck both before release.
