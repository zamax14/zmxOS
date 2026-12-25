# ADR 011: Desktop and session scope

**Status:** Sway on all editions and Hyprland as Experimental on Arch only: Accepted by the owner, 2026-12-25. Everything else Proposed.
**Requirements:** R03. **Tests:** gate E. **Evidence:** [RES-04](../../research/RES-04-desktops-sessions.md).

## Decision
| Session | Debian | Fedora | Arch |
|---|---|---|---|
| Plasma: default and Live | MVP | MVP | MVP |
| GNOME | MVP | MVP | MVP |
| Sway | MVP | MVP | MVP |
| labwc rescue session | MVP | MVP | MVP |
| Hyprland | Not offered | Not offered | Experimental |
| COSMIC, niri | Not available upstream | Experimental, later | Experimental, later |
| Xfce | Next release | Next release | Next release |

"MVP" is scope, not support: levels stay Candidate until gate E passes.

- On the ISO, GNOME depends on spike S8 ([ADR 005](005-provisioning-handoff.md)).
- One full desktop plus Sway per installation. Plasma with GNOME is blocked until tested.
- One display manager and one secret-service provider. Fedora 45 uses oo7; the others use gnome-keyring or KWallet.
- Shared Sway set: Waybar, fuzzel, mako, swaylock, swayidle, kanshi, foot, portal-wlr plus portal-gtk.
- zmxOS owns system-level defaults only and never writes user files without an explicit action. Reset restores only our layer.

## Alternatives
Hyprland everywhere would mean packaging and patching a compositor for Fedora, where it was retired. No tiling session would cut a stated user scenario.

## Consequences
- Sway does not support the proprietary NVIDIA driver, so it is hidden or warned on those machines.
- Sway lacks the interface Orca needs: screen-reader users are directed to Plasma or GNOME.
- Presets must work on Plasma 6.3 and GNOME 48.

**Reversibility:** high.
