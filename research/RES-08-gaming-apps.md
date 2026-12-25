# RES-08: Gaming, desktop applications, codecs and Flatpak policy

| Field | Value |
|---|---|
| Research ID | RES-08 |
| Scope | Steam, Proton, Wine and launchers, performance and capture tools, desktop applications, codecs, Flatpak policy |
| Related IDs | R08; AC-F06, AC-G01, AC-G02, AC-G05; SOFTWARE_CATALOG sections 8 and 11 |
| Date | 2026-12-25; every URL below was accessed on this date |
| Status | Desk research complete; no tests run |
| Versions evaluated | Debian 13.8 (trixie), Fedora 45, Arch rolling as of 2026-12-25; x86_64 only |
| Responsible | Research agent RES-08 |
| Companion data | [compatibility/RES-08.csv](../compatibility/RES-08.csv) |

**Evidence labels**
- **DOC:** documented by a primary source, unless a secondary source is named.
- **META:** seen in package or repository metadata.
- **INFERENCE:** reasoning from the above.
- **UNKNOWN:** not established.

Nothing here has been tested. A package listing shows availability, not that the software works.

## 1. Executive summary

1. **Steam should be native on all three editions, with Flathub as the fallback.** Flathub does not list its Steam build as verified by Valve (META).
2. **The Steam client is 64-bit since 2026-11-11 and runs in a Steam Runtime container** (DOC). Native packages still depend on 32-bit libraries (META), so i386/multilib stays necessary.
3. **Valve supports only the latest Ubuntu LTS** (DOC). No zmxOS edition can claim vendor support for Steam.
4. **Official Proton comes through Steam.** The latest stable tag is 11.0-3, published 2026-11-24 (DOC). GE-Proton should be an explicit opt-in.
5. **Easy Anti-Cheat Linux v2 depends on boot security** and rejects machine owner keys (MOKs) that are not well-known (DOC, read through search extracts).
6. **Proprietary apps and patent-sensitive codecs should not be in the ISO** (recommendation).
7. **Flathub should be the common GUI channel, but not a blanket default.** Browsers, IDEs, terminals, KeePassXC and Steam should stay native where a sound native channel exists.

## 2. Coordinator decisions

These were made by the coordinator, not by this research.

| Decision | Effect |
|---|---|
| Easy Anti-Cheat Linux v2 is a **non-goal for the MVP** | CSV level is Unsupported, with the reason |
| AUR gets **manual instructions only**, never automated | No CSV row recommends AUR |
| AC-G01 **stops at the login window** unless the owner authorises a Steam test account | Proton selection and installation stay unverified |
| Gaming is a **P1 module after the ISOs** | Nothing here blocks the first ISO |

## 3. Steam

### 3.1 Channels

| Edition | Recommended | Version | Evidence | Alternatives |
|---|---|---|---|---|
| Debian | `steam-installer`, contrib | 1:1.0.0.83~ds-3 | META | Valve apt repo (1.0.0.87); Flathub |
| Fedora | `steam`, `rpmfusion-nonfree-steam` | 1.0.0.87-2 | META | Full RPM Fusion nonfree (1.0.0.87-4); Flathub |
| Arch | `steam`, multilib | 1.0.0.87 | META; recommended by ArchWiki | Flathub |

- **Debian:** `steam-installer` depends on `steam-libs-i386` and conflicts with Valve's `steam-launcher`. The user must have one or the other (META).
- **Fedora:** the repo definition ships in Fedora's own `fedora-workstation-repositories` package with `enabled=0` and `gpgcheck=1`. `fedora-third-party` manages it, together with Chrome and the RPM Fusion NVIDIA driver repo (META).
- **Fedora:** a `steam-arch-transition` package migrates the old i686 package to x86_64 (META).
- **Flathub:** `com.valvesoftware.Steam` 1.0.0.87, `verified: false`, last built 2026-09-26 (META).

Sources: [Debian contrib index](https://deb.debian.org/debian/dists/trixie/contrib/binary-amd64/Packages.xz), [Valve repo](https://repo.steampowered.com/steam/), [RPM Fusion Steam repo](https://download1.rpmfusion.org/nonfree/fedora/steam/45/x86_64/), [Arch PKGBUILD](https://gitlab.archlinux.org/archlinux/packaging/packages/steam/-/raw/main/PKGBUILD), [Flathub verification](https://flathub.org/api/v2/verification/com.valvesoftware.Steam/status), [ArchWiki](https://wiki.archlinux.org/title/Steam).

### 3.2 Vendor support

"Currently, Steam for Linux is only supported on the most recent version of Ubuntu LTS with the Unity, Gnome, or KDE desktops" (DOC, [Steam Support](https://help.steampowered.com/en/faqs/view/1114-3F74-0B8A-B784)).

### 3.3 The 32-bit question

- **Client:** "The Steam client is now a 64bit application" and "now runs inside a Steam Runtime container" (DOC, [Valve, 2026-11-11](https://store.steampowered.com/news/app/593110/view/678515036155543747)). GamingOnLinux adds that 32-bit dependencies are still needed ([secondary source](https://gamingonlinux.com/2026/11/steam-update-for-november-11-brings-a-64bit-linux-client-steam-achievement-sets-and-more)).
- **Debian:** i386 has no official kernel or installer. Its remaining purpose is running legacy code, for example through multiarch (DOC, [trixie release notes 5.1.2](https://www.debian.org/releases/trixie/release-notes/issues.en.html)).
- **Fedora:** F45 ships i686 builds of glibc, Mesa, Wine, MangoHud and PipeWire (META, [mirror](https://mirrors.kernel.org/fedora/)). The [proposal to drop i686 in F44](https://fedoraproject.org/wiki/Changes/Drop_i686_support) was reported withdrawn by [Phoronix](https://www.phoronix.com/news/Fedora-44-To-Keep-x86-32-bit). Plans for F46 and later are UNKNOWN.
- **Arch:** multilib matches the main repositories for Mesa and NVIDIA (META).

### 3.4 32-bit graphics packages (META)

| | Mesa Vulkan | NVIDIA |
|---|---|---|
| Debian | `mesa-vulkan-drivers:i386` 25.0.7; backports 26.1.6 | `nvidia-driver-libs:i386` 550.163.01, non-free |
| Fedora | `mesa-vulkan-drivers.i686` 26.3.2 | `xorg-x11-drv-nvidia-libs.i686` 620.85.02, RPM Fusion nonfree |
| Arch | `lib32-vulkan-radeon`, `lib32-vulkan-intel` 26.3.3 | `lib32-nvidia-utils` 620.85.02 |

**Arch provider trap (DOC, ArchWiki):** by default pacman picks `lib32-nvidia-utils` alphabetically for the 32-bit Vulkan driver, whatever the GPU. zmxOS must pass the provider explicitly.

### 3.5 Controllers

- `steam-devices` contains udev rules under an MIT-style licence (DOC, Valve source package).
- It is in Debian main, Fedora's own repository and Arch multilib (META).
- Debian has 1.0.0.83. Valve's changelog for 1.0.0.86 adds 8BitDo and Flydigi devices, DualSense Edge, Xbox One Elite 2, Joy-Con, the Switch 2 GameCube controller and others (DOC). Those may lack access on Debian (INFERENCE).
- Flatpak Steam still needs these rules on the host (ArchWiki).

### 3.6 Native versus Flatpak

| Criterion | Native | Flathub |
|---|---|---|
| Accountability | Distribution or RPM Fusion | Community, unverified |
| Host impact | i386/multilib plus matching 32-bit drivers | Host stays 64-bit; i386 runtime is inside Flatpak |
| Isolation | None from packaging | Partial: `--device=all`, `/mnt`, `/media`, `/run/media` ([manifest](https://github.com/flathub/com.valvesoftware.Steam)) |
| Recent issue | Driver mismatch risk (INFERENCE) | Vulkan crash launching Proton games, fixed 2026-12-22 (DOC, Valve client notes) |

### 3.7 Licence and redistribution

- The [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/), revised 2026-09-10, bars copying or distributing the content and services without Valve's prior written consent, apart from listed exceptions (DOC).
- Debian ships a free downloader in contrib and excludes Valve's files from the source package (DOC, package copyright file).
- RPM Fusion and Arch redistribute the launcher. Their permission basis is UNKNOWN.
- **Recommendation:** never place Steam in an ISO or a zmxOS mirror.

## 4. Proton and community builds

- Steam delivers and updates Proton. Users select it globally or per game. Since 2026-10-13, aliases such as "Proton Stable" can be selected, and Windows non-Steam games run in Proton by default (DOC, Valve client notes).
- The latest stable release is [`proton-11.0-3`](https://github.com/ValveSoftware/Proton/releases).

| Tool | Version | Channel | Integrity and trust |
|---|---|---|---|
| GE-Proton | 11-19, 2026-12-14 | GitHub; unverified Flathub extension | `.sha512sum` next to the archive and no signature asset: this shows integrity, not authorship. "Not affiliated with Valve's Proton" |
| ProtonUp-Qt | 2.16.0 | Flathub, verified; AppImage | GPL-3.0 |
| ProtonPlus | 0.6.10 | Flathub, verified | GPL-3.0-or-later |
| umu-launcher | 1.4.4, 2026-07-25 | Arch multilib; GitHub deb for Debian 13; GitHub rpm for fc43 and fc44 | GPL-3.0; no F45 package or fc45 asset seen |

- GE-Proton outside Steam is supported only through umu (DOC, [README](https://github.com/GloriousEggroll/proton-ge-custom)).
- Heroic uses umu by default with GE-Proton, and Lutris uses it for "GE-Proton (Latest)" (DOC, same README). zmxOS therefore need not install it separately (INFERENCE).
- umu downloads the Steam Runtime on first use (DOC, [README](https://github.com/Open-Wine-Components/umu-launcher)).

### 4.1 Anti-cheat

- **Valve:** Proton supports Easy Anti-Cheat and BattlEye, but EAC must be enabled for each build ([Steamworks](https://partner.steamgames.com/doc/steamdeck/proton)).
- **EAC Linux v2 (coordinator decision: MVP non-goal).** The Fortnite beta opened on 2026-12-02 ([Epic](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta)).
  - It needs TPM 2.0, Secure Boot, measured boot and kernel lockdown. It installs no kernel module ([Epic](https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2)).
  - All enrolled MOKs must be well-known. A locally generated key for DKMS NVIDIA modules would probably fail (INFERENCE).
  - Epic lists setup steps for Bazzite, CachyOS, Debian, Fedora and Ubuntu. None were seen for Arch.
  - Epic's pages redirected to a login, so this rests on search extracts of those pages.
- **Riot:** "We've never officially supported Linux", and Wine cannot satisfy Vanguard's driver requirements (DOC, [Riot](https://www.leagueoflegends.com/en-us/news/dev/dev-vanguard-x-lol/), read through a search extract).
- **EA Javelin:** Battlefield 6, EA FC and Apex Legends are listed as broken by [GamingOnLinux](https://www.gamingonlinux.com/anticheat), a secondary source.
- **Proposed product text:** "Online games with anti-cheat may not run. The publisher decides."

## 5. Wine and launchers

| Tool | Debian | Fedora | Arch | Flathub | Recommended |
|---|---|---|---|---|---|
| Wine | 10.0 | 11.23 | 11.23 | 11.0, unverified | Native |
| Winetricks | 20250102, contrib | 20260125 | 20260125 | Not checked | Native |
| Bottles | None | 52.0, badly outdated | None (AUR) | 67.13, verified | Flathub |
| Lutris | 0.5.19, contrib | 0.5.23 | 0.5.23 | 0.5.23, verified | Native on Fedora and Arch; Flathub on Debian |
| Heroic | None | None | None (AUR) | 2.22.4, verified | Flathub |
| itch | None | None | None (AUR) | 26.22.0, unverified | Flathub, Experimental |

**WoW64**
- **Arch:** built with `--enable-archs=x86_64,i386` and no lib32 dependencies: pure new WoW64 (META, [PKGBUILD](https://gitlab.archlinux.org/archlinux/packaging/packages/wine/-/raw/main/PKGBUILD)).
- **Fedora:** the F45 spec contains a new WoW64 build path and obsoletes the old `wine-wow64` package; i686 packages also ship (META). That x86_64 uses the new path is INFERENCE.
- **Debian:** separate `wine64` and `wine32:i386` packages (META).

**Upstream position (DOC)**
- Bottles is "primarily and officially distributed as a Flatpak" ([README](https://github.com/bottlesdevs/Bottles)).
- Lutris lists Flathub, Fedora and Arch, plus its own openSUSE Build Service repository for Debian 13 ([downloads](https://lutris.net/downloads)).
- Heroic names Ubuntu, Fedora and Arch as supported, not Debian ([downloads](https://heroicgameslauncher.com/downloads)). Version 3.0 is in beta.
- WineHQ publishes trixie packages up to 12.0-rc3 (META, [repository](https://dl.winehq.org/wine-builds/debian/)). Offer it only as an advanced option, because it adds a second Wine source.

## 6. Performance, capture and streaming

| Tool | Debian | Fedora | Arch | Caveats |
|---|---|---|---|---|
| GameMode | 1.8.2 | 1.8.2 | 1.8.2 | Last upstream release 2024-09. Overlap with power-profile daemons needs a test (INFERENCE) |
| MangoHud | 0.7.2 | 0.8.3~rc1 | 0.8.4 | 32-bit games need the 32-bit build |
| Gamescope | 3.16.22, **backports only** | 3.16.31 | 3.17.4 | NVIDIA needs driver 515.43.04+ and `nvidia-drm.modeset=1` ([README](https://github.com/ValveSoftware/gamescope)) |
| GOverlay | 1.0 | 1.8.0 | 2.1.1 | Flathub 2.1.1, verified |
| Moonlight | Flathub 6.2.0 | 6.2.0 | 6.2.0 | Flathub build is verified |
| OBS | 30.2.3 | 32.2.2 | 33.0.3 | **Flathub 33.0.3, verified, recommended**: "officially distributed as a Flatpak on Flathub" and an Ubuntu PPA ([OBS](https://obsproject.com/download)) |
| Sunshine | LizardByte apt, 2026.914 | Flathub, 2026.914 | LizardByte pacman repo | See below |

**Sunshine**
- Upstream prefers distribution packages. The Flatpak lacks KMS capture and needs a privileged host step ([docs](https://docs.lizardbyte.dev/projects/sunshine/latest/md_docs_2getting__started.html)).
- LizardByte's Fedora 45 repository metadata lists only version 0.17.0 (META), so Fedora falls back to Flathub.
- It is a remote-control server. Install it disabled, open no firewall port, and ask before any `input` group change.

## 7. Applications (section 11)

The CSV holds one recommended channel per edition for each candidate, with version, licence and source. This section records the conclusions. **N** is native, **V** a vendor repository, **F+** Flathub verified, **F-** Flathub unverified (Experimental).

| App | Debian | Fedora | Arch | Class | Caveats |
|---|---|---|---|---|---|
| Firefox | N, ESR 153.9 | N 162 | N 162 | FOSS | Recommended default browser. Mozilla's apt repo offers the current release |
| Chromium | N 156 | N 159 | N 159 | FOSS | Debian security trails upstream by three major versions |
| Chrome | V | V | F- | Proprietary | |
| Brave | V | V | F+ | FOSS | Brave [recommends its native packages](https://brave.com/linux/) and calls the Flatpak's sandbox changes unvetted |
| Vivaldi | V | V | N | Proprietary | |
| Edge | V | V | F- | Proprietary | |
| Thunderbird | N ESR | N | N | FOSS | **ID trap:** `org.mozilla.thunderbird` is current; `org.mozilla.Thunderbird` is an ESR last built in May |
| Evolution | N | N | N | FOSS | |
| Slack | F- | F- | F- | Proprietary | Vendor offers deb and rpm and labels Linux beta ([Slack](https://slack.com/help/articles/212924728)) |
| Discord | F+ | F+ | N | Proprietary | Vendor offers deb, rpm, tar.gz and pkg.tar.zst |
| Zoom | F- | F- | F- | Proprietary | Vendor build 7.3.0 is newer than Flathub 7.2.5 |
| Teams | Web | Web | Web | Proprietary | **No desktop Linux client**: web or PWA ([Microsoft](https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements)) |
| Signal | V | F- | N | FOSS | Vendor supports [Debian-based systems only](https://signal.org/download/linux/) |
| Telegram | F+ | F+ | N | FOSS | |
| LibreOffice | N | N | N | FOSS | |
| OnlyOffice | F+ | F+ | F+ | FOSS | Set only one default office suite |
| Okular, Evince, Papers, Zathura, Kate | N | N | N | FOSS | Prefer Papers to Evince on GNOME |
| qpdf, poppler, pdfarranger | N | N | N | FOSS | Covers "PDF tools" |
| Zotero | F- | F- | N 10.0.10 | FOSS | Upstream supports [its tarball and `zotero-deb` only](https://www.zotero.org/support/installation) and warns that sandboxed builds may break |
| Obsidian | F+ | F+ | N | Proprietary | [Free for commercial use](https://obsidian.md/license). Flatpak page says verified but not supported |
| Joplin, Standard Notes | F- | F- | F- | FOSS | |
| Logseq | F+ | F+ | F+ | FOSS | Last Flathub build 2026-04 |
| Ghostwriter | N | N | N | FOSS | Markdown editor |
| Apostrophe | N | F+ | N | FOSS | Markdown editor |
| GIMP, Inkscape, Blender, Darktable, RawTherapee, ImageMagick | N | N | N | FOSS | Blender GPU rendering belongs to the compute module |
| Krita | N 5.2.9 | N 6.0.5 | N 6.0.5 | FOSS | Major versions differ |
| FreeCAD | F+ | F+ | N | FOSS | Not found in F45 repositories |
| Figma | Web | Web | Web | Proprietary | **No official Linux client identified** (INFERENCE from the download page) |
| Penpot | Unknown | Unknown | Unknown | Not recorded | Web app; official source not consulted |
| VLC, mpv | N | N | N | FOSS | Fedora codec limits, section 8 |
| Audacity | N 3.7.3 | N 3.7.9 | N 3.7.9 | FOSS | Flathub 4.0.2 is unverified |
| Kdenlive | N | N | N | FOSS | |
| HandBrake | N | F+ | N | FOSS | RPM Fusion is the Fedora alternative |
| pavucontrol, qpwgraph, Helvum | N | N | N | FOSS | PipeWire tools |
| Ark, File Roller, 7-Zip | N | N | N | FOSS | `7zip` replaces `p7zip`; RAR code carries UnRAR terms |
| Nextcloud | N 3.16 | N 35 | N 35 | FOSS | Vendor directly provides only an AppImage |
| Syncthing | N 1.29 | N 2.2 | N 2.2 | FOSS | Major version differs; no automatic start |
| rclone | N 1.60 | N 1.76 | N 1.76 | FOSS | |
| SMB and NFS clients | N | N | N | FOSS | |
| cryptsetup, gocryptfs, age, GnuPG | N | N | N | FOSS | Encryption |
| Calculators, clocks, calendars | N | N | N | FOSS | Follow the chosen desktop |
| CUPS, SANE, Simple Scan, Skanpage | N | N | N | FOSS | Enable services only on selection |
| KeePassXC | N | N | N | FOSS | Native for browser integration |
| Bitwarden | F+ | F+ | F+ | Bitwarden licence (Flathub metadata) | Arch extra has an older build |
| Flameshot | F+ | F+ | F+ | FOSS | Also native |
| Spectacle, GNOME Screenshot, grim | N | N | N | FOSS | grim for Sway |
| power-profiles-daemon, TLP, UPower, brightnessctl, ddcutil | N | N | N | FOSS | TLP and power-profiles-daemon should be exclusive (INFERENCE) |

**Default applications (INFERENCE):** native and Flatpak apps register through desktop files and MIME types. zmxOS should set defaults once, only for apps the user chose, and never reset them on update.

## 8. Codecs

| Base | Ships | Omits or restricts | Evidence |
|---|---|---|---|
| Debian | FFmpeg, x264, x265, OpenH264, GStreamer "ugly"; Mesa with `video-codecs=all` | `libdvdcss` is absent; `libdvd-pkg` in contrib builds it locally | META, [Mesa rules](https://sources.debian.org/data/main/m/mesa/25.0.7-2+deb13u1/debian/rules) |
| Fedora | `ffmpeg-free`, `noopenh264`; Cisco OpenH264 repository enabled by default | Full FFmpeg, x264, x265, GStreamer "ugly"; Mesa H.264, H.265 and VC-1 | META. The Mesa spec sets no codec option; upstream defaults to [`all_free`](https://sources.debian.org/data/main/m/mesa/26.3.3-1/meson.options) |
| Arch | FFmpeg, x264, x265, OpenH264, `libdvdcss`; Mesa with `video-codecs=all` | None identified | META, [Mesa PKGBUILD](https://gitlab.archlinux.org/archlinux/packaging/packages/mesa/-/raw/main/PKGBUILD) |

- **Fedora full codecs:** RPM Fusion free has `ffmpeg` 9.0.3 and `mesa-va-drivers-freeworld` 26.3.2; nonfree has `intel-media-driver` 26.3.5 (META). The freeworld Mesa must match Fedora's Mesa, or updates may stall or acceleration be lost (INFERENCE).
- **OpenH264:** Cisco's patent cover requires that its binary is "separately downloaded to an end user's device", that the user can disable it, and that an attribution text is shown (DOC, [licence](http://www.openh264.org/BINARY_LICENSE.txt)). Baking it into an ISO would not meet that.

**Distribution-level policy (recommendation, not legal advice)**
1. Use each base's packages unmodified, from its own repositories.
2. On Fedora, offer RPM Fusion codecs as a labelled opt-in after installation.
3. Do not mirror or rebuild patent-affected codecs.
4. Do not ship or automate `libdvdcss`.
5. Get legal review before a public ISO. Debian and Arch images would themselves contain H.264/H.265 code, with zmxOS as the distributor.

## 9. Flatpak policy

**Proposed channel rule, first match wins**
1. Needs host integration: native or vendor repository.
2. Upstream names a preferred channel that zmxOS can automate: use it.
3. The native version is current enough: native.
4. Flathub verified.
5. Flathub unverified, labelled Experimental.
6. AUR: manual instructions only (coordinator decision).

**Not Flatpak by default**

| Type | Reason |
|---|---|
| IDEs, terminals, file managers | Flathub calls them "generally not well-suited" ([requirements](https://docs.flathub.org/docs/for-app-authors/requirements)). The Flathub VS Code page says the repackaging is not supported by Microsoft |
| Browsers | Native messaging for password managers is unresolved ([Mozilla bug 1942175](https://bugzilla.mozilla.org/show_bug.cgi?id=1942175)) |
| KeePassXC, Steam | Host sockets, devices and drivers |
| Container tools, debuggers, VPN clients | Host daemons and privileges (INFERENCE) |

**Verified does not mean strongly sandboxed.** VS Code, KeePassXC and OBS request `host` filesystem access; Lutris requests `home` (META). The Control Center should show permissions.

**Remotes**
- **Fedora:** `fedora-flathub-remote` still points at a filter file, but its F45 content is only `# Unfiltered` (META). It applies when third-party repositories are enabled. The change targeted [Fedora 38](https://fedoraproject.org/wiki/Changes/UnfilteredFlathub). The state of Fedora's own Flatpak remote is UNKNOWN.
- **Debian and Arch:** Flatpak 1.16.6 and 1.18.6 are packaged (META). zmxOS would add Flathub with consent.
- **Verified-only subset:** supported ([docs](https://docs.flathub.org/docs/for-users/installation)). It would hide Steam, Chrome, Slack, Zoom, Signal, VLC and Blender, so it fits an option, not the default.

**Terms**
- Hosted content must allow legal redistribution; other sources must use `extra-data` (DOC, requirements above).
- Distributors that preinstall Flathub content were told to rebuild images with updated runtimes ([Flathub, 2025-10-24](https://docs.flathub.org/blog/enhanced-license-compliance-tools)).
- The [website terms](https://flathub.org/terms-and-conditions) bar reselling or exploiting the "Service" without written permission. Whether that covers a distribution's default remote is UNKNOWN.

## 10. Proposed tests (none executed)

| ID | Test | Success | Needs |
|---|---|---|---|
| RES08-G1 | 64-bit `vulkaninfo --summary` | Expected GPU listed, not `llvmpipe` | GPU |
| RES08-G2 | 32-bit `vulkaninfo` | Expected driver enumerated | Debian only; Fedora and Arch have no 32-bit package (META) |
| RES08-G3 | Compare 32- and 64-bit driver versions | They match | VM |
| RES08-G4 | Start Steam as a new user | Bootstrap completes and the **login window** appears | Network and display; no account |
| RES08-G5 | Run small, freely licensed 32- and 64-bit Direct3D programs with GE-Proton through umu | Both render through Vulkan | GPU for a real pass; no account |
| RES08-G6 | Run a Vulkan demo under Gamescope and MangoHud; `gamemoded -t` | No errors, overlay visible | GPU |
| RES08-G7 | Connect a controller by USB and Bluetooth | Active user can read input | Physical hardware |
| RES08-G8 | Resolve the gaming plan with GPU compute off | No CUDA or ROCm package (AC-F06) | None |
| RES08-A1 | Install, start, update and remove | Each step succeeds; user data kept | VM |
| RES08-A2 | A1 plus opening an associated file or link | Chosen app opens; default survives an update | VM |
| RES08-A3 | Pair a password manager with each browser package | Extension connects | VM; an account for Bitwarden |
| RES08-C1 | Play H.264, H.265, AV1 and AAC samples | Results match the documented codec set | VM; licensed samples |
| RES08-C2 | `vainfo` before and after the codec opt-in | Expected profiles appear | AMD or Intel GPU |

- **Needs a Steam account:** viewing Proton settings, installing Proton through Steam, running Steam titles.
- **Needs hardware:** performance, HDR, VRR, suspend, Bluetooth controllers, hardware encoding.
- **AC-F06 so far:** Fedora's `steam` requirements list no CUDA or ROCm (META). RES08-G8 would confirm all editions.

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| 32- and 64-bit graphics drivers diverge | Update as one transaction; RES08-G3 |
| Debian or Fedora ends 32-bit support | Keep Flathub Steam as a tested fallback; recheck each release |
| Debian's gaming stack is old | Offer backports for Mesa and Gamescope; state the limits |
| Unverified packages are compromised | Label them; never preselect |
| Native and Flatpak copies coexist | One variant per logical ID |
| Local MOK blocks EAC v2 titles | Document it; MVP non-goal |
| Codec redistribution liability | Legal review before a public ISO |

## 12. Unknowns and what would settle them

| Unknown | Settled by |
|---|---|
| Debian's 1.0.0.83 launcher with the new containerised client | RES08-G4 on clean Debian 13 |
| Steam's container under restricted user namespaces | RES08-G4 on each security profile |
| Steam and NVIDIA repositories together on Fedora | RES08-G3 with both enabled |
| umu on Fedora 45 | RES08-G5 with the copy integrated in Heroic |
| Flatpak browsers with KeePassXC | RES08-A3 |
| Fedora hardware decoding after opt-in | RES08-C2 |
| Fedora i686 plans after F45 | Check FESCo decisions each release |
| Launcher redistribution basis in RPM Fusion and Arch | Ask the packagers |
| Current Sunshine package for Fedora 45 | Check LizardByte's release assets |
| Penpot; Fedora's own Flatpak remote | Read their official sources |

## 13. Source gaps

- **Bot challenges, not bypassed:** Fedora Docs, the Fedora forge, dl.fedoraproject.org package listings, the RPM Fusion howto, the WineHQ wiki, the Debian wiki and packages.debian.org. Archive indexes, a kernel.org mirror and dist-git were used instead. Fedora's third-party policy text and RPM Fusion's own guidance are therefore unread.
- **Login redirect:** Epic's EAC v2 pages, read through search extracts.
- **Licences** in the CSV are as declared in Arch or Flathub metadata, or entered as "proprietary". They were not audited, and may differ from other builds.
- **Versions** move daily on Arch and Flathub. Refresh the CSV before relying on it.

## 14. Decisions left to the owner

1. May proprietary apps appear in the first-run selection? *Recommendation: yes, unchecked and labelled.*
2. On Fedora, enable only the narrow Steam and NVIDIA repositories, or all of RPM Fusion? *Recommendation: narrow by default; full set as the codec opt-in.*
3. Commission a legal review of codecs before any public ISO?
4. Authorise a dedicated Steam test account? *Without one, AC-G01 stops at the login window.*
5. Full Flathub or verified-only by default? *Recommendation: full, with verification status shown.*

## 15. Changes from the first version of this report

- **Sunshine on Fedora:** LizardByte repository replaced by Flathub, after its F45 metadata showed only 0.17.0.
- **Arch codecs:** now records that Arch ships `libdvdcss`.
- **AUR and EAC v2:** now follow the coordinator decisions in section 2.
- **Previously unchecked, now confirmed (META):** Edge and Vivaldi rpm repositories, PDF, encryption and accessory packages, and `lib32-vulkan-intel`.
