# ADR 010: CLI contract with a small Kirigami chooser

**Status:** Proposed. **Requirements:** R02, R09, R14. **Tests:** AC-C06, AC-D07. **Evidence:** [RES-06](../../research/RES-06-catalog-provisioning.md), [RES-03](../../research/RES-03-installer-rescue.md).

## Decision
- The `zmxos` CLI with JSON output is the only logic contract: plan, apply, status, export, import.
- One small Qt6/Kirigami **chooser** calls it. It selects tools, shows licence, source, size and conflicts, and reviews the plan. It runs before Calamares in the Live session and again after installation.
- The chooser is in the MVP because graphical selection is P0 in R02. The full Control Center is P1 and grows from the same app.
- **Selection rule (Accepted by the owner, 2026-12-25):** every tool is optional and appears during installation and in the catalog of the running system. Nothing optional is preselected; a preset marks boxes only after the user picks it. Both places read the same catalog.
- `zmxos doctor` is a read-only command that explains problems. The identity assistant is an optional first-login page. See [RES-11](../../research/RES-11-developer-utilities.md).
- Open existing tools for app browsing, display, network, printers and firmware instead of rebuilding them.

## Coordinator note
RES-06 proposed a CLI-only MVP and RES-03 a separate chooser. A CLI alone would not satisfy R02, so the chooser stays, limited to selection and review.

## Alternatives
Calamares pages (C++ per base and version, or no conflict display), GTK/libadwaita (preferable only if GNOME were the default), Tauri, Slint, Flutter and iced (packaging or accessibility gaps), TUI (weak for screen readers).

## Consequences
Installation has two windows in sequence. If user tests reject that, embed the chooser as a Calamares page.

**Reversibility:** high.
