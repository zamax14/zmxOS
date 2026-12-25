# RES-04: Desktops, graphical sessions and personalization

| Field | Value |
|---|---|
| Research ID | RES-04 |
| Scope | Desktops, compositors, login, session plumbing, tiling composition, theming, default apps, recovery session |
| Date | 2026-12-25 (all sources accessed on this date) |
| Status | Desk research complete. **Nothing here has been tested.** |
| Versions evaluated | Debian 13.8 (trixie, plus trixie-backports; forky for outlook), Fedora 45 (release + updates), Arch rolling 2026-12-25; x86_64 only |
| Requirements | R03; related R02, R05, R11 |
| Acceptance criteria | AC-E01, AC-E02, AC-E03, AC-E04; informs AC-A02, AC-B02 |
| Catalog | SOFTWARE_CATALOG.md section 2 |
| Matrix | [`compatibility/RES-04.csv`](../compatibility/RES-04.csv) |

**Evidence labels**

- **DOC**: stated by a primary source.
- **META**: read from package or repository metadata. It proves that a package exists, not that it works.
- **INFERENCE**: our reasoning from DOC or META.
- **UNKNOWN**: not established.

## 1. Summary

Owner decisions are already reflected: Plasma is the default, Sway is the tiling session on all editions, Hyprland is Experimental on Arch only, and Xfce moves to the next release.

| Session | Debian 13.8 | Fedora 45 | Arch | Plan |
|---|---|---|---|---|
| KDE Plasma | 6.3.6 | 6.8.4 | 6.8.4 | MVP, default. Recommended for the Live image |
| GNOME | 48.7 | 51.2 | 51.2 | MVP (recommended) |
| Sway | 1.10.1 | 1.12 | 1.12 | MVP, shared tiling session; not on NVIDIA |
| labwc "Safe session" | 0.8.3 | 0.20.2 | 0.20.3 | MVP, recovery only (recommended) |
| Hyprland | backports 0.55.2 | retired | 0.57.2 | Experimental on Arch; Unsupported by zmxOS on Debian and Fedora |
| COSMIC | absent | 1.12.0 | 1.12.0 | Experimental on Fedora and Arch; Unsupported on Debian |
| niri | absent | 26.04 | 26.04 | Experimental on Fedora and Arch; Unsupported on Debian |
| Xfce (X11) | 4.20.2 | 4.20.4 | 4.20.5 | Deferred to the next release |
| Cinnamon, MATE, LXQt, River, Wayfire | see 2 | see 2 | see 2 | Deferred |

"MVP" is a target. Every combination stays Candidate or Unknown until its gate E tests pass.

Main findings:

1. Sway is the only one of Sway, Hyprland and niri present in the stable official repositories of all three bases (META).
2. Current Plasma and GNOME have no X11 login session. Debian 13 still ships both, but the shared contract should be Wayland, with XWayland for X11 apps.
3. NVIDIA on Debian 13 is the weakest combination when Debian's packaged driver 550 is used.
4. Fedora 45 moved its default secret storage to oo7, so the keyring mapping differs by edition.
5. Sway lacks the interface Orca needs. Screen-reader users should be directed to GNOME or Plasma.
6. For the MVP, allow one full desktop plus Sway. Block Plasma + GNOME together until AC-E03 is tested.

## 2. Versions and availability

Sources (META):

- Debian: <https://deb.debian.org/debian/dists/trixie/main/binary-amd64/Packages.xz>, and the same path for `trixie-backports` and `forky`
- Fedora: <https://dl.fedoraproject.org/pub/fedora/linux/releases/45/Everything/x86_64/os/> and <https://dl.fedoraproject.org/pub/fedora/linux/updates/45/Everything/x86_64/>
- Arch: <https://geo.mirror.pkgbuild.com/extra/os/x86_64/extra.db>

| Component | Debian 13 | Debian forky | Fedora 45 | Arch |
|---|---|---|---|---|
| Plasma desktop | 6.3.6 | 6.7.4 | 6.8.4 | 6.8.4 |
| GNOME Shell | 48.7 | 51.0 | 51.2 | 51.2 |
| COSMIC session | none | none | 1.12.0 | 1.12.0 |
| Xfce session | 4.20.2 | 4.20.5 | 4.20.4 | 4.20.5 |
| Cinnamon | 6.4.10 | 6.6.9 | 6.8.7 | 6.8.7 |
| MATE session | 1.26.1 | 1.26.1 | 1.28.0 | 1.28.2 |
| LXQt session | 2.1.1 | 2.4.0 | 2.5.0 | 2.5.0 |
| Hyprland | backports 0.55.2 | 0.57.2 | none | 0.57.2 |
| Sway | 1.10.1 | 1.12 | 1.12 | 1.12 |
| niri | none | none | 26.04 | 26.04 |
| River | none | none | 0.5.1 | 0.5.2 |
| labwc | 0.8.3 | 0.20.3 | 0.20.2 | 0.20.3 |
| Wayfire | 0.9.0 | not listed | 0.10.1 | 0.11.0 |

### 2.1 Hyprland

**Debian 13: official backports.**

- Debian describes backports as "as-is", less tested than stable, and to be selected individually (DOC, <https://backports.debian.org/>).
- The dependency set is mixed (META): `hyprland` needs `libhyprutils12`, `libaquamarine10` needs `libhyprutils10`, and `libhyprlang2` needs `libhyprutils13`.
- INFERENCE: one process may load three versions of the same C++ library, which is a crash risk.

**Fedora 45: retired.**

- Dist-git records "Retired: Fails to install" (META, <https://src.fedoraproject.org/rpms/hyprland>).
- Upstream points Fedora users to the `lionheartp/Hyprland` Copr (DOC, <https://wiki.hypr.land/Getting-Started/Installation/>).
- That Copr labels its repositories "unofficial" and "provided as-is by owner" (DOC, <https://copr.fedorainfracloud.org/coprs/lionheartp/Hyprland/>). The trust anchor is one individual.

**Upstream position.** Upstream officially supports Arch and NixOS only, and warns that point releases "will have major issues" (DOC, installation page above).

**Decision:** Experimental on Arch. Unsupported by zmxOS on the other two, for the reasons above.

### 2.2 COSMIC and niri on Debian

- COSMIC has only unowned packaging requests, #1120089 and #1130240 (META, <https://wnpp.debian.net/?type%5B%5D=ITP&type%5B%5D=RFP&project=cosmic>).
- niri has an intent-to-package open since 2024 (DOC, <https://bugs.debian.org/1065355>).

### 2.3 Alternatives considered

| Option | Assessment |
|---|---|
| Self-maintained zmxOS repository | Makes the project responsible for security updates to a full compositor stack. Not recommended for the MVP |
| Personal Copr | Third-party trust. Never a default |
| OBS repositories | Not evaluated: UNKNOWN |
| Move Debian edition to forky | Would bring Hyprland and newer desktops, but forky is still testing |

## 3. Session state

| Topic | Finding |
|---|---|
| Plasma X11 | Starting X11 sessions was retired in Plasma 6.8, released 14 October 2026. X11 apps run through XWayland (DOC, <https://kde.org/announcements/plasma/6/6.8.0/>). Debian 13 still ships `kwin-x11` 6.3.6 (META) |
| GNOME X11 | Fedora removed the packages in F43; the upstream removal target was GNOME 50 (DOC, <https://fedoraproject.org/wiki/Changes/WaylandOnlyGNOME>). Debian 13 still ships `gnome-session-xsession` 48 (META) |
| GDM 50+ | X11 support removed, except launching other desktops' X11 sessions with a per-user X server (DOC, <https://download.gnome.org/sources/gdm/50/gdm-50.alpha.news>) |
| Xfce | 4.22pre1 was released on 16 December 2026; the final is planned for 1 February 2027 (DOC, <https://wiki.xfce.org/releng/4.22/roadmap>). `xfwl4` is experimental and "not recommended as a daily driver" (DOC, <https://docs.xfce.org/xfce/xfwl4/start>) |
| River | The window manager is now a separate program (DOC, <https://codeberg.org/river/river>) |
| Hyprland config | Moved to Lua in 0.55. The older format works only "for a few releases" (DOC, <https://hypr.land/news/update55/>) |
| niri and XWayland | Needs `xwayland-satellite` 0.7 or later (DOC, <https://niri-wm.github.io/niri/Xwayland.html>). Fedora and Arch ship 0.8.3; Debian has none (META) |

A web search summary mentioned an Ubuntu 26.04 bug in which GDM 50 fails to start other desktops' X11 sessions. The bug itself was not read, so treat it as UNKNOWN. It matters for Xfce in the next release.

### 3.1 NVIDIA

**Explicit sync**

- NVIDIA support arrived with the r555 series and needs fixes present in kernel 6.8 or newer (DOC, <https://forums.developer.nvidia.com/t/wayland-information-for-r555-beta-release/214275>).
- Sway added it in 1.11 (DOC, <https://github.com/swaywm/sway/releases/tag/1.11>), so Debian's 1.10 lacks it.

**Driver sources on Debian 13**

| Source | State |
|---|---|
| Debian packages | 550.163.01 in both trixie and backports (META). Predates explicit sync: **the weak point** |
| NVIDIA's APT repository for Debian 13 | Lists `nvidia-open` 620.70.10 (META, <https://developer.download.nvidia.com/compute/cuda/repos/debian13/x86_64/Packages>). Third-party vendor repository, so opt-in |
| NVIDIA's `.run` installer | Debian's wiki says Debian 13 is unsupported by these from v595 (DOC, <https://wiki.debian.org/NvidiaGraphicsDrivers>). This statement does **not** cover the APT repository |

INFERENCE: NVIDIA's APT driver would remove the explicit-sync gap for Plasma and GNOME on Debian. Driver choice belongs to the hardware research.

**By session**

- **Sway:** the proprietary driver is not officially supported. Version 1.12 starts with a message instead of refusing, but the policy "hasn't changed" (DOC, <https://github.com/swaywm/sway/releases/tag/1.12>). INFERENCE: Debian's 1.10 needs `--unsupported-gpu`. zmxOS should mark Sway Unsupported on this driver.
- **Sway hybrid:** powering outputs off can freeze the desktop when an external monitor is attached to the NVIDIA GPU (DOC, <https://github.com/swaywm/sway/wiki>).
- **GNOME 51:** removed legacy NVIDIA interfaces (DOC, <https://release.gnome.org/51/>).
- **Plasma 6.8:** triple buffering by default on NVIDIA (DOC, release announcement).
- **niri:** documents a high-VRAM workaround (DOC, <https://niri-wm.github.io/niri/Nvidia.html>).
- **Hyprland:** says a setup "almost on par" with AMD and Intel is possible, with caveats (DOC, <https://wiki.hypr.land/Nvidia/>).

### 3.2 Displays

| Session | Fractional / mixed DPI | VRR | HDR |
|---|---|---|---|
| Plasma | Yes (INFERENCE) | Yes (INFERENCE) | Yes, improved in 6.8 (DOC) |
| GNOME 48 | Default state UNKNOWN | Default state UNKNOWN | First system-level support (DOC, <https://release.gnome.org/48/>) |
| GNOME 50+ | On by default (DOC, <https://release.gnome.org/50/>) | On by default (DOC) | Yes (DOC) |
| Sway | Yes (INFERENCE) | Yes (INFERENCE) | From 1.12, Vulkan renderer only (DOC) |
| niri | Yes (DOC, project README) | Yes (DOC, <https://niri-wm.github.io/niri/Configuration%3A-Outputs.html>) | No option in the output documentation |
| COSMIC | Yes (INFERENCE) | UNKNOWN; sources conflict | Planned for Epoch 3 (DOC, <https://system76.com/blog/post/cosmic-epoch-2-and-3-roadmap>) |
| Xfce X11 | Weak with mixed DPI (INFERENCE) | Driver-dependent (INFERENCE) | No (INFERENCE) |

## 4. Session plumbing

| Function | Plasma | GNOME | Sway |
|---|---|---|---|
| Login, Debian | SDDM | GDM | Installed manager, else greetd + tuigreet |
| Login, Fedora | Plasma Login Manager | GDM | Installed manager, else SDDM or greetd |
| Login, Arch | Plasma Login Manager | GDM | Installed manager, else greetd + tuigreet |
| Portal backends | KDE + GTK | GNOME + GTK | wlr + GTK |
| Polkit agent | polkit-kde | Built into the shell | lxqt-policykit |
| Screen sharing | KDE portal | GNOME portal | wlr portal |
| Lock / idle | Built in | Built in | swaylock / swayidle |
| Input method (INFERENCE) | Fcitx5 | IBus | Fcitx5 |

### 4.1 Login managers

- Fedora KDE changed its default from SDDM to Plasma Login Manager in F44; upgraded systems keep SDDM (DOC, <https://fedoraproject.org/wiki/Changes/PlasmaLoginManager>).
- Plasma Login Manager is not in Debian 13 (META).
- Fedora's Sway group installs SDDM; its Xfce group installs LightDM (META, Fedora 45 comps).
- Sway 1.12 officially supports being started by a display manager (DOC).
- greetd and tuigreet are in all three repositories (META).

### 4.2 Secret storage

- Fedora 45's accepted change makes oo7 the default "across all desktops" and adds its PAM module next to the existing keyring entries (DOC, <https://fedoraproject.org/wiki/Changes/oo7_Secrets_Service_Provider>).
- One user reported that after an F44 to F45 upgrade gnome-keyring still owned the D-Bus name and oo7 failed with `NameTaken` (user report, <https://discussion.fedoraproject.org/t/207314>).

| Edition | Plasma | GNOME, Sway |
|---|---|---|
| Debian | KWallet + PAM | gnome-keyring + PAM |
| Fedora | UNKNOWN which provider is active; test T05 | oo7-daemon + `pam_oo7` |
| Arch | KWallet + PAM | gnome-keyring + PAM |

KeePassXC is offered as an application, never as an automatic provider.

### 4.3 Accessibility

| Session | Orca |
|---|---|
| GNOME, Plasma, COSMIC, niri | Provide `org.freedesktop.a11y.KeyboardMonitor`, according to the Sway pull request below. KWin's current source and niri's documentation confirm it for those two (DOC, <https://niri-wm.github.io/niri/Accessibility.html>) |
| Sway | Not provided. Orca commands leak into applications. The pull request adding it was closed without merging (DOC, <https://github.com/swaywm/sway/pull/9331>) |
| Hyprland | UNKNOWN |
| Debian 13 Plasma 6.3 | UNKNOWN; the KWin check used current source |

On-screen keyboards also differ (META). Maliit is in Debian and Fedora, Onboard and Squeekboard are in Debian and Arch, and wvkbd is only in Debian. No single one covers all three. Plasma ships its own `plasma-keyboard` on Fedora and Arch.

### 4.4 Several desktops together

Portals already select backends per desktop through `XDG_CURRENT_DESKTOP` and `DESKTOP-portals.conf` (DOC, <https://flatpak.github.io/xdg-desktop-portal/docs/portals.conf.html>). Debian's Sway, labwc, Xfce, LXQt and Cinnamon packages ship such a file (META).

The conflicts are resources with a single owner:

- **Login manager:** one enabled `display-manager.service`.
- **Secrets:** one owner of `org.freedesktop.secrets`.
- **Notifications:** one daemon per session.
- **Autostart:** Debian installs polkit agents into `/etc/xdg/autostart` (META), where they can start in the wrong session.

| Combination | MVP rule |
|---|---|
| One full desktop + Sway | Allow. The full desktop owns login and secrets |
| Any + Safe session | Allow |
| Plasma + GNOME | Block until T11 passes |
| Hyprland + Sway (Arch) | Allow as Experimental |
| Two active login managers | Never |

Sway helpers should be systemd user units bound to the Sway session, not global autostart entries.

## 5. Tiling sessions

| Criterion | Sway | Hyprland | niri |
|---|---|---|---|
| Stable official repos | All three | Arch only | Fedora, Arch |
| Configuration stability | Long-lived text format (INFERENCE) | Recently changed to Lua | KDL, with includes since 25.11 (DOC, <https://niri-wm.github.io/niri/Configuration%3A-Include.html>) |
| NVIDIA | Unsupported upstream | Workable with caveats | "Seems to work fine" (README) |
| Orca | No | UNKNOWN | Basic |
| Result | MVP | Arch, Experimental | Post-MVP; reconsider if it reaches Debian |

### 5.1 Sway composition

Every row is packaged in all three official repositories (META).

| Role | Debian | Fedora | Arch |
|---|---|---|---|
| Bar | waybar 0.12 | waybar 0.16 | waybar 0.16 |
| Launcher, power menu | fuzzel | fuzzel | fuzzel |
| Notifications | mako-notifier | mako | mako |
| Lock, idle, wallpaper | swaylock, swayidle, swaybg | same | same |
| Clipboard | wl-clipboard, cliphist | same | same |
| Screenshots | grim, slurp, swappy | same | same |
| Polkit agent | lxqt-policykit | same | same |
| Displays | kanshi, wdisplays | same | same |
| Audio | pavucontrol | same | same |
| Network, Bluetooth | network-manager-applet, blueman | same | same |
| Keys | brightnessctl, playerctl | same | same |
| Terminal, files | foot, thunar | foot, Thunar | foot, thunar |
| Portals | xdg-desktop-portal-wlr, -gtk | same | same |

Notes:

- The shared Waybar config must work on 0.12, the oldest version.
- `nwg-displays` is not in Fedora, hence wdisplays.
- cliphist keeps clipboard history on disk. Exclude password-manager entries and offer a clear action.
- Fedora has three mutually exclusive config packages: `sway-config-fedora`, `-minimal` and `-upstream` (META). Prefer `-minimal` or `-upstream` so Fedora's defaults do not compete with zmxOS ones.

**Hyprland on Arch** replaces lock, idle, wallpaper, portal and polkit with hyprlock, hypridle, hyprpaper, xdg-desktop-portal-hyprland and hyprpolkitagent. The rest is reused.

**niri** needs the GNOME portal for screencasting plus the GTK portal (DOC, <https://niri-wm.github.io/niri/Important-Software.html>).

### 5.2 Bars and shells

| Option | State | Position |
|---|---|---|
| Waybar | Active; in all three | Use |
| Quickshell | Debian backports 0.3.0, Fedora 0.2.1 snapshot, Arch 0.3.2 | A toolkit: zmxOS would own the shell code. Defer |
| Noctalia | 5.8.0 on Fedora and Arch; not in Debian 13. Upstream MIT (<https://github.com/noctalia-dev/noctalia>) | Ready-made shell; consider with niri |
| AGS / Astal | No official package found. AUR only on Arch. Fedora's `ags` is an unrelated game engine | Skip |
| HyprPanel | Archived 27 April 2026 (DOC, <https://github.com/Jas-SinghFSU/HyprPanel>) | Reject |

### 5.3 Renamed or inactive projects

| Project | State | Action |
|---|---|---|
| swww | Archived 31 October 2025; continues as awww (DOC, <https://github.com/LGFae/swww>). Only Arch packages it | Rename in the catalog; use swaybg |
| rofi-wayland | Merged into rofi 2.0 (DOC, <https://github.com/lbonn/rofi>). Debian 13 still has 1.7.5 | Drop the fork; prefer fuzzel |
| wofi | "Not being actively maintained" (DOC, <https://hg.sr.ht/~scoopta/wofi>) | Avoid |
| wlogout | Last push July 2024 (META, GitHub API) | Avoid; use a fuzzel menu |
| tofi | Last push December 2024 (META, GitHub API) | Avoid |

## 6. Theming and presets

**Shareable.** The Settings portal standardizes `color-scheme`, `accent-color`, `contrast` and `reduced-motion` (DOC, <https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.Settings.html>).

**Not shareable**

- libadwaita apps follow the system accent and high contrast by default (DOC, <https://gnome.pages.gitlab.gnome.org/libadwaita/doc/main/styles-and-appearance.html>). Do not force themes through a user `gtk.css`.
- GNOME offers a set list of accents (DOC, <https://release.gnome.org/47/>), so map the zmxOS accent to the nearest.
- Panels, gestures and shortcuts are specific to each desktop.
- Accent support under Sway is UNKNOWN.
- For Qt outside Plasma, qt6ct is in all three (META).

**Preset principle.** zmxOS writes only system layers it owns. User files change only on an explicit action.

| Session | zmxOS layer | User layer |
|---|---|---|
| Plasma | Global theme under `/usr/share/plasma/look-and-feel/` (<https://develop.kde.org/docs/plasma/>) plus files in a directory listed in `$XDG_CONFIG_DIRS`. KDE merges key by key and user values win (DOC, <https://develop.kde.org/docs/administration/kiosk/introduction/>) | `~/.config` |
| GNOME | dconf system database and profile; users can override (DOC, <https://help.gnome.org/admin/system-admin-guide/stable/dconf-custom-defaults.html>) | User dconf |
| Sway | `/etc/sway/config.d/*`, included by the default config (DOC, <https://github.com/swaywm/sway/blob/master/config.in>) | `~/.config/sway/config` |
| niri | A zmxOS KDL file loaded with `include` (DOC) | `config.kdl` |
| labwc | `/etc/xdg/labwc` with `--merge-config` (DOC, <https://labwc.github.io/labwc-config.5.html>) | `~/.config/labwc` |

- **Reset:** restore package-owned files, show a diff, then clear only the keys the user confirms.
- **Trap:** a personal Sway or niri config replaces the system file completely. Any seeded user file should be little more than one `include` line.

**Assets**

| Asset | Licence (META) | Note |
|---|---|---|
| Inter, Fira Code, Cascadia Code, JetBrains Mono, Noto | OFL-1.1 (Fedora metadata; some with reserved font names) | Debian's JetBrains Mono file lists Apache-2 for the source; audit before bundling |
| Nerd Fonts | OFL-1.1 for the Arch JetBrains Mono build | Not in Debian 13 under the names checked; coverage differs |
| Papirus, Bibata | GPL-3 family | Bibata is Debian official, AUR on Arch, absent from Fedora |
| Breeze, Adwaita | LGPL / CC-BY-SA family | Default icons and cursors |

Install these from distribution packages; do not bundle copies. Wallpaper and presets must be original zmxOS work.

## 7. Default apps and recovery

**Default apps**

- Ship `mimeapps.list` in the system XDG layer; change user choices only on request.
- `xdg-terminal-exec` is in all three (0.12.3 Debian, 0.14.4 elsewhere). It reads `/etc/xdg/xdg-terminals.list` and per-desktop variants. Its specification is still "proposed", without guaranteed compatibility (DOC, <https://github.com/Vladimir-csp/xdg-terminal-exec>).

**Safe session (recommended).** labwc + foot + fuzzel with `WLR_RENDERER=pixman`, a documented software renderer (DOC, <https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md>).

- It is a conventional floating desktop, active upstream, and in all three repositories.
- On Debian, labwc is about 713 KiB installed and `libwlroots-0.18` about 1.2 MiB, before other dependencies (META).
- It still needs working kernel display output. Pair it with a basic-graphics boot entry and a text login beneath it.

| Alternative | Why not first |
|---|---|
| Xfce on X11 | Independent of Wayland, but larger and deferred |
| IceWM | Small, but needs Xorg |
| Text login only | Keep as the last layer; not friendly alone |

## 8. Live image

Use Plasma on all three editions. It matches the default, is packaged everywhere and handles scaling well. The first ISO is Debian, so the reference version is Plasma 6.3.6, not 6.8. Test installer behaviour there first.

GNOME is the fallback if the installer choice favours GTK.

## 9. Risks

| Risk | Mitigation |
|---|---|
| Debian trails by five Plasma minors and three GNOME majors | Build presets for the oldest version; add per-edition overrides |
| NVIDIA with Debian's 550 driver | Hide Sway; mark other sessions Experimental until tested; evaluate NVIDIA's APT repository as opt-in |
| Two secret providers after upgrade | Post-install check of the D-Bus owner |
| Arch update breaks a compositor | Safe session plus snapshots |
| Hyprland config churn | Keep it Experimental; write only the Lua format |
| Third-party repository compromise | No Copr or AUR package in any default |
| Sway marketed as accessible | State the Orca limitation at selection time |

## 10. Unknowns and proposed tests

| Test | Settles | Method |
|---|---|---|
| RES04-T01 | Base function per session (AC-E01) | VM: login, terminal, network, audio, files, lock, notifications, clipboard, logout |
| RES04-T02 | Hyprland on Arch | Fresh install, one-hour session, one full system update, repeat |
| RES04-T03 | Screen sharing | Firefox and Chromium: window and monitor capture |
| RES04-T04 | Login managers | Start each offered session from each manager; confirm only one is enabled |
| RES04-T05 | Secret storage | Store a secret, reboot, read without a prompt; record the D-Bus owner. Repeat after an F44 to F45 upgrade |
| RES04-T06 | Safe session | Boot with `nomodeset`; start labwc with pixman |
| RES04-T07 | Presets | Edit user config, update the preset, reset, compare |
| RES04-T08 | Accessibility | Orca start, Insert+H, flat review, keyboard-only use, high contrast; include Plasma 6.3 |
| RES04-T09 | Input methods | IBus and Fcitx5 in GTK, Qt, Electron and XWayland apps |
| RES04-T10 | Displays | Physical: two monitors with different scales, suspend, hotplug, VRR; hybrid NVIDIA |
| RES04-T11 | Plasma + GNOME together | Alternate logins; check portals, secrets, polkit and default apps |

Each test passes only with recorded evidence for the exact edition and version.

## 11. Decisions

| Decision | State |
|---|---|
| Plasma as default | Decided by owner |
| Sway on all editions; Hyprland Experimental on Arch only | Decided by owner |
| Xfce in the next release | Decided by owner |
| Plasma on the Live image | Recommended; open |
| GNOME in the MVP | Recommended; open |
| labwc Safe session | Recommended; open |
| Block Plasma + GNOME for the MVP | Recommended; open |
| NVIDIA scope on Debian 13 | Open; depends on the driver-source choice |

## 12. Source gaps and corrections

**Gaps**

- Repology returned no data; distribution indexes were used directly.
- COSMIC's VRR and NVIDIA behaviour rest on conflicting secondary sources.
- OBS repositories and most non-official channels were not evaluated.
- Several display claims are INFERENCE, as marked.
- Debian licences in the CSV are taken from Fedora or Arch metadata, not from Debian copyright files.

**Corrections to the first version of this report**

- The "no Debian 13 support from v595" statement covers NVIDIA's `.run` installer only, not its APT repository.
- AGS is not packaged by Fedora. The Fedora package called `ags` is Adventure Game Studio (META, <https://src.fedoraproject.org/rpms/ags>).
- Noctalia's absence from Debian 13 is now confirmed under both its current and former names.
