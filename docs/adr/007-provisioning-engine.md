# ADR 007: Small engine over native managers

**Status:** Accepted (S1 and S2 passed 2026-12-25, [SPK-01](../../research/SPK-01-phase1-s1-s3.md)). **Requirements:** R04, R07, R09. **Gate:** spikes S1 and S2. **Evidence:** [RES-06](../../research/RES-06-catalog-provisioning.md), [RES-09](../../research/RES-09-dev-tools.md).

## Decision
A Python engine: catalog, then resolver, then thin adapters for apt, dnf5, pacman and Flatpak. mise installs user-scope developer tools; uv owns Python projects; rustup owns Rust.

- **Resolver:** ordered rules, dependency closure and conflict checks. Native managers solve versions, so no constraint solver.
- **Ledger:** a root-owned record of what existed before, what was requested and what was added. Uninstall touches only that.
- **Adapters:** `preview`, `apply`, `update`, `detect`, `verify`, `remove`. Argument arrays, never a shell. Re-simulate right before applying and stop if the plan changed.
- **Arch:** a full upgrade is its own visible step; never sync databases without upgrading. pacman's print mode hides conflict removals, so the adapter checks them itself. Previews run against a temporary synced copy of the databases, because the installed ones may be older than what the upgrade will use.
- **Ledger rules from S1:** ownership comes from the real inventory before the run; packages removed by a conflict are recorded and offered back; dependency cleanup is limited to ledger entries.
- Repository key imports are shown as their own step, because `dnf5 -y` accepts them silently.
- Existing runtime managers are detected and respected.

## Alternatives
| Option | Why not |
|---|---|
| **mise bootstrap** for system packages | Strongest rival: covers the three managers with a JSON plan. RES-06 reports no dependency-level preview, no declarative removal on Fedora and no validated privilege boundary. **Rejected by S1**: hides dependencies and side removals, cannot uninstall on Fedora, keeps no ownership record |
| Ansible | Runtime weight, partial Flatpak check mode, playbooks can run anything. Fine for test VMs |
| PackageKit | Weak Arch integration and flag-race CVE-2026-41651 |
| Nix or home-manager | A second package universe |
| Go or Rust | Static binaries, but no official bindings for apt and libdnf5, and a slower edit cycle |

## Consequences
We own three parsers of native output, covered by recorded fixtures and a nightly Arch job. A run is a sequence, not a transaction: recovery is re-run or snapshot.

**Reversibility:** medium; catalog and plan formats do not depend on the engine.
