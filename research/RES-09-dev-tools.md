# RES-09: Development tools, containers, cloud and databases

| Field | Value |
|---|---|
| Research ID | RES-09 |
| Date | 2026-12-25. Every source below was accessed on this date. |
| Status | Research complete, nothing tested. No level above Candidate is claimed. |
| Requirements | R07 |
| Acceptance criteria | AC-D06, AC-G03, AC-G04 |
| Catalog | SOFTWARE_CATALOG sections 1 (Terminal utilities, Sistema/observación, Compilación base, Archivos/backup), 3, 4, 5, 9, 10 |
| Versions evaluated | Debian 13.8 (trixie), Fedora 45 (release plus updates), Arch core/extra as of 2026-12-25; x86_64 only |
| Machine-readable matrix | [`compatibility/RES-09.csv`](../compatibility/RES-09.csv): 425 capabilities, 3 editions, 1275 rows |

**Evidence labels.** DOC: documented by a primary source. META: seen in package or registry metadata. INFERENCE: reasoned from evidence, not stated by a source. UNKNOWN: not established. None of these is a test result.

**Coordinator decisions recorded here** (made by the coordinator, not by this research):

- **CD-1.** Copr and AUR are never defaults. mise on Fedora comes from a zmxOS repo package or a hash-pinned binary (spike S1). AUR-only entries get manual instructions.
- **CD-2.** The Podman finding (CVE-2026-57231 on trixie 5.4.2) was re-verified by the coordinator. The default is option (b) in section 6.1, with a recheck at release.

## 1. Executive summary

1. **Channel order:** native package, then a signed vendor repo, then mise in user scope, then a container.
2. **Debian vendor repos go through extrepo** (0.14, in Debian main). Its [data](https://salsa.debian.org/extrepo-team/extrepo-data/-/tree/master/repos/debian) has trixie entries for Docker, VS Code, gh, HashiCorp, OpenTofu, Kubernetes, Helm, Trivy, Temurin, .NET, mise, PGDG, Tailscale and others (META).
3. **mise is the default runtime manager**, with uv for Python projects and rustup for Rust. One active manager per language.
4. **Set mise `paranoid=["config"]`.** Default trust follows the file path, so later edits to a trusted config stay trusted (DOC).
5. **Rootless Podman is the default engine; Docker is opt-in.** Debian needs the CD-2 mitigations.
6. **Never add a user to the `docker` group silently.** Docker documents it as root-level (DOC).
7. **Database servers run as loopback-bound containers with generated secrets.** Clients are installed natively.
8. **Prefer OpenTofu, Valkey and OpenSearch.** MinIO, LocalStack community and Volta are Unsupported. Bitnami images are never referenced.
9. **Match packages by upstream project, not by name.** Several names refer to different software (section 2.1).
10. **Do not use Espressif's EIM apt repo as documented.** Its instructions set `[trusted=yes]`, which disables signature checks (DOC).

## 2. Coverage

The CSV is the full per-tool record. This section explains what a reader or a resolver could get wrong.

**Index sources (META)**

- Debian: [trixie](https://deb.debian.org/debian/dists/trixie/) main, contrib and non-free, plus trixie-backports main. Release file dated 2026-11-21.
- Fedora: [releases/45](https://dl.fedoraproject.org/pub/fedora/linux/releases/45/Everything/x86_64/os/) and [updates/45](https://dl.fedoraproject.org/pub/fedora/linux/updates/45/Everything/x86_64/).
- Arch: [core and extra](https://geo.mirror.pkgbuild.com/extra/os/x86_64/); [AUR RPC](https://aur.archlinux.org/rpc/v5/info) for AUR entries.
- Others: [mise registry](https://github.com/jdx/mise/tree/main/registry), mise-versions.jdx.dev, PyPI, npm, Packagist, RubyGems, Docker Hub, Flathub and JetBrains release APIs, GitHub releases.

**CSV result by level**

| Edition | Candidate | Experimental | Unknown | Unsupported |
|---|---|---|---|---|
| Debian | 405 | 12 | 4 | 4 |
| Fedora | 398 | 16 | 7 | 4 |
| Arch | 401 | 20 | 0 | 4 |

### 2.1 Resolver traps (META)

| Trap | Detail |
|---|---|
| Same name, different software | Fedora `act` is Autodesk's Automatic Component Toolkit, not nektos/act. Debian `loki` is genetics software. Arch `railway` is a train-travel app. `task` is Taskwarrior on Fedora and Arch; Task is `go-task`. `yq` is kislyuk's tool on Debian and Arch, mikefarah's on Fedora; Arch has the latter as `go-yq`. PyPI `dbt` 2.x is proprietary; the open package is `dbt-core`. AUR `antidote` is not the zsh plugin manager, which is `zsh-antidote`. |
| Renamed binary | Debian `fdfind` and `batcat`. Arch `helix` (Fedora and upstream: `hx`) and `zeditor` for Zed. |
| Misleading package | Debian `default-mysql-server` installs MariaDB. Fedora has no `wget` package; `wget2-wget` is a compatibility shim. |
| Tool inside another package | `psql` is in Arch `postgresql-libs` and Fedora `postgresql`. `clangd` and `clang-format` are in Fedora `clang-tools-extra` and Arch `clang`. `fastboot` is in `android-tools` on Fedora and Arch. |
| Very old in Debian | gradle 4.4.1, kotlin 1.3.31, scala 2.11, groovy 2.4, eslint 6.4, npm 9.2, typescript 4.9, plantuml 1.2020.2, rclone 1.60, protobuf 3.21 |
| End of life in Debian | nodejs 20.19.2. Node 20 ended 2026-04-30 ([schedule](https://github.com/nodejs/Release/blob/main/schedule.json), DOC). |

### 2.2 Notable gaps

"mise" means the registry has an entry. The CSV names the single recommended channel.

| Tool | Debian 13 | Fedora 45 | Arch | Fallback or note |
|---|---|---|---|---|
| Ghostty | community .deb only | Copr | 1.4.0 | kitty or foot |
| WezTerm | none | Copr nightly | git snapshot | Flathub (verified); last tagged release 2024-02-03 |
| Nushell | extrepo | 0.99.1, stale | 0.118.0 | mise |
| Starship | 1.22.1 | none | 1.28.1 | mise |
| Zellij, lazydocker, watchexec, curlie, websocat | none | none | yes | mise |
| chezmoi | none | 2.75.0 | 2.75.0 | mise |
| Task, difftastic | none | yes | yes | mise |
| jj | none | none | 0.48.0 | mise |
| gh | 2.46.0 | 2.104.0 | 2.108.0 | vendor repo on Debian |
| glab | 1.53.0 | 1.137.0 | 1.141.0 | mise on Debian |
| uv, Ruff | none | 0.13.14, 0.17.7 | 0.14.0, 0.17.8 | mise |
| Node | 20 (EOL) | 22, 24, 26 | 26, LTS 22 and 24 | mise |
| Bun, Deno | none | none | yes | mise |
| Go | 1.24 (backports 1.27) | 1.27.5 | 1.27.5 | mise on Debian |
| .NET 10 | Microsoft repo | native | native | |
| Zed | none | none (third-party Terra repo) | 1.34.0 | vendor tarball |
| Trivy | vendor repo | 0.69.3 | 0.77.0 | |
| kubectl | 1.32.3 | 1.33 to 1.37 | 1.37.4 | mise 1.38.0; pkgs.k8s.io |
| k3d | none | none | none | mise |
| OpenTofu | vendor repo | 1.13.11 | 1.13.11 | |
| Terraform, Packer | HashiCorp repo | HashiCorp repo | extra | BUSL-1.1 |
| VirtualBox | Oracle repo 7.2.24 | RPM Fusion 7.2.22 | 7.2.24 | Oracle's Fedora directory stops at 44 |
| MongoDB server | not in the trixie repo | none | AUR | container |
| act (nektos) | none | name collision | 0.2.99 | mise |

### 2.3 Channels resolved after the first report

| Item | Result | State |
|---|---|---|
| Perforce P4 CLI | Perforce's apt tree has Ubuntu suites only; its yum tree has RHEL 9 and 10 (`p4-cli` 2026.2, proprietary); Arch has AUR `p4` | Debian Unknown; Fedora and Arch Experimental |
| OVF tooling | Broadcom's portal shows a login and no readable version; AUR `vmware-ovftool` is flagged out of date. [open-vmdk](https://github.com/vmware/open-vmdk) (Apache-2.0) is a possible alternative, packaged in Fedora 45 (0.3.12, META), not evaluated | Unknown; Arch Experimental |
| Render CLI | [Official release archives](https://github.com/render-oss/cli/releases) 2.46.1, Apache-2.0 | Resolved |
| Vercel CLI | mise and npm, 69.10.0, Apache-2.0 | Resolved |
| netcoredbg | [Samsung release archive](https://github.com/Samsung/netcoredbg/releases) 3.2.0-1092, MIT | Resolved |
| Symfony CLI | Cloudsmith repos hold 5.23.0 for trixie and Fedora 45; release binary for Arch; AGPL-3.0 | Resolved |
| Leiningen on Fedora | Not in the Fedora 45 index; mise has it | Resolved |
| NetBird on Fedora | Vendor yum repo, 0.85.2 | Resolved |
| Google Cloud CLI on Fedora | Vendor repo targets EL9 and EL10, not Fedora | Experimental |
| RStudio | Daily builds target Ubuntu jammy and RHEL 9 only; stable page not checked | Unknown on Debian and Fedora |
| mssql-tools on Fedora | Microsoft's Fedora 45 repo exists but does not contain it | Unknown |

### 2.4 Rejected as host package layers

Homebrew, Snap and Nix each add another manager without filling a remaining gap. snapd is also absent from Arch's official repos (META). This is a design recommendation, not an incompatibility finding.

## 3. Runtime version management (AC-D06)

| Criterion | mise | asdf | Per-language managers |
|---|---|---|---|
| Coverage | Languages plus hundreds of CLIs | Plugin-based | One language each |
| Install source | Prebuilt core and `aqua:` backends | Plugins run scripts | uv uses prebuilt Python; pyenv builds from source |
| Integrity | Node checksums and OpenPGP; attestations for precompiled Python and Ruby; SHA-256 for Go, Deno, Bun; Cosign, Minisign, SLSA where declared | Depends on the plugin | nvm verifies checksums; the rest not reviewed |
| New-release delay | 24 hours by default | not found | not found |
| Lockfile | `mise.lock` with checksums | versions only (INFERENCE) | uv.lock, rust-toolchain.toml |
| Shell | Prompt hook in terminals | Shims | Mostly shell hooks |
| IDE and GUI | Shims in the login profile | Shims | Varies |
| Debian / Fedora / Arch | vendor repo / CD-1 / extra | none / none / AUR | Uneven |
| Maintenance | Daily releases; one dominant author | Active, 0.20.3 on 2026-12-24 | uv, rustup, fnm, juliaup, SDKMAN! active; Volta unmaintained |

Sources (DOC): mise [security](https://mise.jdx.dev/security.html), [paranoid mode](https://mise.jdx.dev/paranoid.html), [shims](https://mise.jdx.dev/dev-tools/shims.html), [IDE integration](https://mise.jdx.dev/ide-integration.html), [lockfile](https://mise.jdx.dev/dev-tools/mise-lock.html), [installation](https://mise.jdx.dev/installing-mise.html); [Volta README](https://github.com/volta-cli/volta), which itself recommends mise.

### 3.1 mise trust model (DOC)

- A `mise.toml` with only plain tool versions and tasks loads without trust. Hooks, `[env]`, templates, tool options and settings need trust.
- A mise command typed in a terminal trusts the project's config automatically. `mise install`, `mise run`, `mise exec` and `mise watch` also imply trust. CI trusts by default.
- Default trust is bound to the path. A later edit, including one made by a coding agent, stays trusted and can run on the next `cd`.
- `paranoid=["config"]` binds trust to content and turns off automatic trust. mise recommends it for projects where coding agents work. The setting is global-only, so a project cannot change it.
- mise is not a sandbox for the commands a user approves.

### 3.2 Coexistence rules (recommendation)

1. One active manager per language. Detect `~/.nvm`, `~/.pyenv`, `~/.sdkman`, `~/.asdf` and rustup. Keep what exists, and do not activate mise for that language without a user decision.
2. uv owns Python project environments and interpreters. mise only supplies the uv binary where no native package exists.
3. rustup owns Rust toolchains. mise already delegates to it (DOC).
4. Never override `/usr/bin/python3`. mise warns that an unresolved shim can silently run the system binary (DOC). Set `not_found_system_fallback=false`, and decide on `not_found_auto_install` with it.
5. Never use `--break-system-packages`. [PEP 668](https://peps.python.org/pep-0668/) marks distro interpreters as externally managed.
6. Default Node is 26, LTS since 2026-10-28. Node 24 is in maintenance.
7. Do not run direnv and mise `[env]` for the same project.

### 3.3 Conda

Anaconda's [terms](https://www.anaconda.com/legal/terms/terms-of-service) require a paid plan for for-profit organizations with more than 200 employees or contractors, unless exempt. Miniconda has its own EULA, but the platform terms apply when it reaches Anaconda's platform (DOC). Offer micromamba or [Miniforge](https://github.com/conda-forge/miniforge), whose only default channel is conda-forge. Do not auto-activate `base`.

## 4. Shell, terminal and dotfiles

| Layer | Mechanism | Evidence |
|---|---|---|
| Login PATH and shims | `/etc/profile.d/zmxos.sh` | Arch and Fedora package sources read the directory (META). Debian: INFERENCE; its source page was not readable. |
| Fedora interactive shells | `/etc/bashrc` and `/etc/zshrc` also read `profile.d` | META. The script must be idempotent. |
| Fish | `/usr/share/fish/vendor_conf.d/zmxos.fish` | [Fish docs](https://github.com/fish-shell/fish-shell/blob/master/doc_src/language.rst) (DOC) |
| Bash and Zsh interactive | One marked include line in the user's rc file, added after a diff and consent, sourcing `/usr/share/zmxos/shell/init.*` | Design proposal |
| Debian binary names | `fd` and `bat` aliases in that init file, not links in `/usr/bin` | Design proposal |

- The include line must be removable, and the sourced file must do nothing when a tool is absent.
- On Debian, creating `~/.bash_profile` stops `~/.profile` from loading (mise docs, DOC). zmxOS must not create it.
- **Atuin.** History is local and [works without an account](https://github.com/atuinsh/atuin); sync is optional and end-to-end encrypted (DOC). The upstream config template shows `auto_sync = true` and `update_check = true` as defaults. Ship an opt-in config with both off, and never register an account.
- **Terminal default.** Use the desktop's own. Offer kitty on every edition and foot for tiling sessions.
- **Frameworks.** Install none by default. Oh My Zsh, Zinit and Antidote mostly come as git clones, without signed packages.

## 5. Editors and IDEs

| Editor | Channel | Terms and notes |
|---|---|---|
| VS Code | [Microsoft apt and yum repos](https://code.visualstudio.com/docs/setup/linux); manual on Arch | The [licence](https://code.visualstudio.com/license) forbids sharing, publishing or renting the software. Download only, never in the ISO. Telemetry has a partial opt-out. |
| `code` on Arch | extra 1.138.0 | The MIT "Code - OSS" build, not the Microsoft product |
| VSCodium | Project repo on Debian and Fedora; Flathub (verified) on Arch | MIT. Uses Open VSX. The project states that Microsoft [prohibits marketplace use by other products](https://github.com/VSCodium/vscodium/blob/master/docs/extensions.md). |
| Zed | Arch native; [vendor tarball](https://zed.dev/docs/linux) elsewhere | GPL/AGPL. Needs Vulkan. `default.json` turns diagnostics and metrics on. |
| JetBrains | Toolbox tarball 3.10.2 with published SHA-256 | IntelliJ [lists Debian 13 and Fedora 44/45](https://www.jetbrains.com/help/idea/installation-guide.html); Arch is not listed. Paid features need an account. |
| Android Studio | Vendor tarball | [SDK terms](https://developer.android.com/studio/terms) bar redistribution. |
| Sublime Text | Vendor repo; manual on Arch | The [EULA](https://www.sublimetext.com/eula) forbids distribution. |

**Avoid Flatpak for IDEs.** The sandbox separates an editor from host compilers, shims, debuggers and container sockets (INFERENCE, to be tested). Microsoft lists deb, rpm and snap as its official Linux packages, not Flatpak (DOC). The Flathub entries for VS Code, Zed and Android Studio are not shown as verified (META). VSCodium on Arch is the exception, because CD-1 excludes AUR. Flathub is fine for API and database GUIs.

## 6. Containers and virtualization (AC-G03)

### 6.1 Podman and Docker

| Criterion | Podman | Docker |
|---|---|---|
| Privilege | Rootless, no root daemon | Root daemon; the [docker group grants root-level privileges](https://docs.docker.com/engine/install/linux-postinstall/) |
| Debian 13 | 5.4.2 native, no backport | 26.1.5 native; 29.10.2 vendor |
| Fedora 45 | 6.2.1 native | 29.10.2, both `moby-engine` and vendor |
| Arch | 6.2.1 native | 29.10.2 native; rootless extras only in AUR |
| Vendor support | not applicable | [Debian 12 and 13](https://docs.docker.com/engine/install/debian/); [Fedora 43 to 45](https://docs.docker.com/engine/install/fedora/); no Arch repo found |
| Firewall | Podman 6 needs nftables | Published ports bypass ufw and firewalld (DOC) |

**CVE-2026-57231.** A malicious image can copy host environment variables into a container, including all of them through a `*` pattern. The [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2026-57231) lists trixie 5.4.2 as vulnerable, with fixes in 5.8.4 and 6.0.0. Options considered:

- (a) Hold the Debian container module until Debian publishes a fix.
- (b) Ship it with digest-pinned trusted images, containers started from a clean environment, and a visible warning. **Chosen as the default by CD-2, with a recheck at release.**
- (c) Use rootless Docker on Debian only.

**Version gap.** [Podman 6.0.0](https://github.com/podman-container-tools/podman/releases/tag/v6.0.0) removed slirp4netns, iptables, CNI, cgroups v1 and BoltDB, and enabled network isolation by default. Shared configuration must work on 5.4 and 6.2: use pasta, Netavark and nftables only.

**Setup rules**

- Check `/etc/subuid` and `/etc/subgid`. Docker rootless requires at least 65,536 IDs; Podman [can fail without entries](https://github.com/podman-container-tools/podman/blob/main/rootless.md).
- Rootless containers cannot bind ports below 1024 by default. Do not change the sysctl silently.
- [`podman compose`](https://docs.podman.io/en/latest/markdown/podman-compose.1.html) is a wrapper around an external provider and prefers `docker-compose`. Enable the user-level Podman socket only when Compose is selected.
- Docker opt-in: rootless first, from the vendor repo on Debian and Fedora, which also carries the rootless extras. Show the plan before removing `docker.io`, `podman-docker`, `containerd` or `runc`.
- Docker's nftables backend is [experimental](https://docs.docker.com/engine/network/firewall-nftables/). Rules made with `nft` are not supported next to its default backend. Publish ports on 127.0.0.1 by default.
- Dev Containers: set `dev.containers.dockerPath` to `podman`. Microsoft calls Podman 5+ ["mostly compatible"](https://code.visualstudio.com/remote/advancedcontainers/docker-options). Do not advertise it before test T09-03.
- Distrobox covers tools from other distros without mixing host packages (R07). Its README says isolation is not a goal, so never call it a sandbox. The 2.0.0 Go rewrite was released on 2026-12-25; all three editions still package 1.8.

### 6.2 Virtual machines

- Default to KVM, QEMU, libvirt and virt-manager, native on all editions. GNOME Boxes covers the simple case.
- Prefer `qemu:///session`. Joining the `libvirt` group for `qemu:///system` is a separate, explained choice.
- libvirt places its bridge in a [firewalld `libvirt` zone](https://libvirt.org/firewall.html) (DOC). Docker's forward-drop policy may break VM networking on the same host (INFERENCE).
- VirtualBox is Experimental: out-of-tree modules, Secure Boot signing, and a [changelog](https://www.virtualbox.org/wiki/Changelog-7.2) with fixes for each new kernel, including 7.3. The Extension Pack is [free only for personal and educational use](https://www.virtualbox.org/wiki/Licensing_FAQ), so it is never installed automatically.

## 7. Kubernetes, IaC and cloud

| Item | State | Action |
|---|---|---|
| kubectl | Supported within [one minor version](https://kubernetes.io/releases/version-skew-policy/) of the server. Debian ships 1.32; upstream is at 1.38. | Pin per project with mise |
| Terraform, Packer | [BUSL-1.1](https://github.com/hashicorp/terraform/blob/main/LICENSE), IBM as licensor; bars competitive hosted or embedded offerings | Offer with a notice; default to OpenTofu (MPL-2.0) |
| Vagrant | Repo licence file is MIT; last release 2025-08-21 | Deferred |
| Bitnami | Versioned free images [moved to an unmaintained legacy registry](https://github.com/bitnami/containers/issues/83267) in 2025 | Never reference; use official images |
| MinIO | [Repo archived](https://github.com/minio/minio) and "no longer maintained"; it points to AIStor, which has its own licence | Unsupported. Evaluate SeaweedFS or RustFS (both Apache-2.0). |
| LocalStack | [Repo archived](https://github.com/localstack/localstack); the [free plan](https://www.localstack.cloud/pricing) is non-commercial and needs an auth token | Unsupported in presets |
| Azure CLI | Microsoft's apt repo has no trixie suite | Native everywhere |

No CLI may log in, open a tunnel or register a runner during installation.

## 8. Databases and services (AC-G04)

**Containers for servers, native packages for clients.** Native major versions differ by edition (PostgreSQL 17, 18.3, 18.7; MariaDB 11.8, 12.3, 13.1), and native servers add system services and host-level data migrations. Native servers remain an advanced option.

| Service | Licence | Recommendation |
|---|---|---|
| PostgreSQL | PostgreSQL | First release |
| MariaDB | GPL-2.0 | First release |
| Valkey | BSD-3-Clause | First release, instead of Redis |
| Redis 8 | [RSALv2, SSPLv1 or AGPLv3](https://github.com/redis/redis/blob/unstable/LICENSE.txt) | Deferred |
| MongoDB | [SSPL](https://www.mongodb.com/legal/licensing/community-edition) | Opt-in container. The trixie repo has only tools and mongosh; the server (8.0.40) is in the bookworm suite (META). |
| Elasticsearch | Source AGPL, SSPL or Elastic; [releases under the Elastic License](https://www.elastic.co/pricing/faq/licensing) | Deferred; prefer OpenSearch (Apache-2.0) |

**Safe defaults**

- Publish as `127.0.0.1:PORT:PORT`.
- Generate a random password per instance. Store it with mode 0600 or as a Podman secret. Never export it in a profile.
- Never set `POSTGRES_HOST_AUTH_METHOD=trust`; the [image docs](https://github.com/docker-library/docs/blob/master/postgres/content.md) advise against it.
- Use named volumes. The PostgreSQL image changed its data path in version 18, so templates must be version-aware.
- No autostart. Uninstall keeps data unless the user confirms deletion.
- Run services as user-level Quadlet units, pinned by digest.

**Clients.** `psql`, `mariadb`, `sqlite3` and `valkey-cli` natively. DBeaver CE is the common GUI: vendor repo on Debian, Flathub on Fedora, native on Arch.

## 9. Mobile and embedded

| Topic | Finding |
|---|---|
| Android SDK | [Terms](https://developer.android.com/studio/terms) require acceptance and bar redistribution. The user runs [`sdkmanager --licenses`](https://developer.android.com/tools/sdkmanager); zmxOS never answers for them. |
| adb, fastboot | Debian 34.0.5; Fedora and Arch 37.0.1 |
| Android udev rules | Debian `android-sdk-platform-tools-common`, Arch `android-udev`. No Android rules file was found in Fedora 45's release file lists, so Fedora is Unknown. [Google's docs](https://developer.android.com/studio/run/device) use the `plugdev` group. |
| Emulator | Needs [KVM access](https://developer.android.com/studio/run/emulator-acceleration); `emulator -accel-check` reports it |
| Serial access | `dialout`, or `uucp` on Arch ([PlatformIO](https://docs.platformio.org/en/latest/core/installation/udev-rules.html)). Read the owning group from the device, ask first, and say that a new login is needed. Never `chmod a+rw`. |
| PlatformIO | uv tool, 6.2.0. Ship its udev rules as a reviewed zmxOS copy on Debian and Fedora; Arch packages them. |
| ESP-IDF 6.1.1 | Upstream now installs through [EIM](https://github.com/espressif/esp-idf/blob/master/docs/en/get-started/linux-setup.rst). Its apt example uses `[trusted=yes]`. Use the `espressif/idf` container. |

## 10. First-release proposal (52 entries)

Channels: N native, V vendor repo, M mise, C container, F Flathub, T vendor tarball, Z zmxOS repo or pinned binary (CD-1), X manual instructions (CD-1).

| # | Entry | Deb | Fed | Arch | Verify |
|---|---|---|---|---|---|
| | **Base, in every developer preset** | | | | |
| 1 | git | N | N | N | `git --version` |
| 2 | curl | N | N | N | `curl --version` |
| 3 | ripgrep | N | N | N | `rg --version` |
| 4 | fd | N | N | N | `fdfind --version` on Debian, else `fd --version` |
| 5 | bat | N | N | N | `batcat --version` on Debian, else `bat --version` |
| 6 | fzf | N | N | N | `fzf --version` |
| 7 | jq | N | N | N | `echo '{}' \| jq .` |
| 8 | yq (mikefarah) | M | N | N | `yq --version` mentions mikefarah |
| 9 | btop | N | N | N | `btop --version` |
| 10 | tmux | N | N | N | `tmux -V` |
| 11 | zsh | N | N | N | `zsh --version` |
| 12 | fish | N | N | N | `fish --version` |
| 13 | starship | N | M | N | `starship --version` |
| 14 | zoxide | N | N | N | `zoxide --version` |
| 15 | kitty | N | N | N | `kitty --version` |
| 16 | mise | V | Z | N | `mise doctor` |
| 17 | neovim | N | N | N | `nvim --version` |
| 18 | restic | N | N | N | `restic version` |
| | **General Developer** | | | | |
| 19 | gcc, make, libc headers | N | N | N | compile and run hello.c |
| 20 | clang, clangd | N | N | N | `clangd --version` |
| 21 | cmake, ninja | N | N | N | `cmake --version` |
| 22 | gdb | N | N | N | `gdb --version` |
| 23 | gh | V | N | N | `gh --version` |
| 24 | lazygit | N | N | N | `lazygit --version` |
| 25 | delta | N | N | N | `delta --version` |
| 26 | just | N | N | N | `just --version` |
| 27 | direnv | N | N | N | `direnv version` |
| 28 | chezmoi | M | N | N | `chezmoi doctor` |
| 29 | VS Code | V | V | X | `code --version` |
| 30 | VSCodium | V | V | F | `codium --version`; launch on Arch |
| 31 | JetBrains Toolbox | T | T | T | process starts |
| | **Backend and Frontend** | | | | |
| 32 | uv and Python | M | N | N | `uv run python -V` |
| 33 | Ruff | M | N | N | `ruff --version` |
| 34 | Node 26 LTS | M | M | M | `node -e 'console.log(1)'` |
| 35 | pnpm | M | M | M | `pnpm --version` |
| 36 | Bun | M | M | M | `bun --version` |
| 37 | Rust (rustup) | N | N | N | `cargo new`, then `cargo run` |
| 38 | Go | M | N | N | `go run hello.go` |
| 39 | JDK 25 | N | N | N | `javac --version` |
| 40 | .NET 10 SDK | V | N | N | `dotnet --info` |
| 41 | PHP and Composer | N | N | N | `composer --version` |
| 42 | Bruno | F | F | F | app launches |
| 43 | pre-commit | N | N | N | `pre-commit --version` |
| | **Databases** | | | | |
| 44 | Clients: psql, sqlite3, mariadb | N | N | N | `sqlite3 :memory: 'select 1'` |
| 45 | PostgreSQL server | C | C | C | `psql -h 127.0.0.1 -c 'select 1'` |
| 46 | Valkey server | C | C | C | `valkey-cli ping` |
| 47 | DBeaver CE | V | F | N | app launches |
| | **Platform and DevOps** | | | | |
| 48 | Podman and Compose | N (CD-2) | N | N | rootless run of a pinned test image |
| 49 | Docker Engine | V | V | N | `docker run hello-world` |
| 50 | Distrobox | N | N | N | `distrobox version` |
| 51 | kubectl, Helm, k9s, kind | M | M | M | `kubectl version --client` |
| 52 | OpenTofu | V | N | N | `tofu version` |

MariaDB server reuses the entry 45 template. KVM/libvirt and Ansible are the next additions; both are native everywhere.

**Deferred, by group**

| Group | Reason |
|---|---|
| Android Studio, Flutter, ESP-IDF, PlatformIO, KiCad | Licence flow, udev rules and real-device tests |
| VirtualBox | Out-of-tree modules and Secure Boot |
| Terraform, Packer, Redis, MongoDB, Elasticsearch | Licence notice UX must exist first |
| MinIO, LocalStack, Volta, cargo-watch | Unsupported: archived, unmaintained or changed terms |
| Ghostty, WezTerm, Zed, Nushell, Zellij | No native package on at least one edition; second wave |
| Cloud CLIs, VPN clients, GitLab Runner | Account-bound |
| Observability, Kafka, RabbitMQ, vector and graph databases | Service templates come later |
| Long-tail languages | Channel known, no curated test yet |
| Trivy, Grype, Syft, Semgrep, OSV-Scanner | Second wave; no channel problem |
| asdf, nvm, fnm, pyenv, SDKMAN!, juliaup | Detect and respect; do not install by default |

## 11. Licence, redistribution and trust

| Class | Examples | Rule |
|---|---|---|
| Open source, distro-signed | Most CLI and build tools | May be on the ISO, subject to the licence review for the ISO |
| Open source, vendor-signed | Docker CE, gh, OpenTofu, mise | Pin the key fingerprint; restrict each repo to its named packages |
| Open source, checksum or attestation | mise backends, Miniforge | Record hash and provenance |
| Source-available | Terraform, Packer (BUSL); MongoDB, Redis Insight, Compass (SSPL); Elasticsearch | Notice before install; never on the ISO by default |
| Proprietary | VS Code, JetBrains, Android SDK, Sublime, Postman, SQL Server, P4 | Vendor download only; user accepts terms |
| Personal builds | AUR, Copr | CD-1: manual instructions, owner named |

## 12. Risks

| Risk | Mitigation |
|---|---|
| Podman CVE on Debian | CD-2; recheck the tracker for every release |
| mise depends on one dominant author (about 7,400 commits; the next person has about 670) | Keep standard `mise.toml`; asdf-style `.tool-versions` as an exit path |
| Vendor repo missing for a new Fedora release | CI probes every repo URL before an edition is announced |
| Arch drift | Test against dated snapshots; pin tools with mise |
| Licence or terms change | `license_checked` date per entry; recheck per release |
| Container ports exposed | Loopback default and a check of listening sockets after start |
| Name collision installs the wrong tool | Catalog stores the upstream URL; CI compares it with package metadata |

## 13. Unknowns and proposed tests

All tests are proposals. None has been run.

| Test ID | Unknown | Test that settles it |
|---|---|---|
| T09-01 | Do GUI sessions inherit `/etc/profile.d` under SDDM, GDM and greetd? | One VM per login manager; start an editor from the menu and print `PATH` |
| T09-02 | Can system-level mise config enforce `paranoid`? | Set it system-wide, edit a trusted `mise.toml`, expect refusal |
| T09-03 | Dev Containers on Podman 5.4 and 6.2 | Open one sample repo on each edition |
| T09-04 | Docker and libvirt NAT on one host | Run both; check guest DNS and egress with firewalld on and off |
| T09-05 | docker-compose 2.26 with Debian's Podman socket | Two services and a named volume |
| T09-06 | SELinux labels for bind mounts on Fedora | Mount with and without `:Z` |
| T09-07 | udev rules for Android, serial and debug probes | Connect real devices on each edition |
| T09-08 | Podman mitigations on Debian | Set a dummy variable, run a crafted local image, confirm it does not leak under the zmxOS launcher |
| T09-09 | Two versions per runtime (AC-D06) | Two projects each for Python, Node or Bun, and Rust or Go; run and compile in shell and IDE |
| T09-10 | Database defaults (AC-G04) | Start, load fake data, confirm loopback-only listener, restart, uninstall, confirm data is kept |
| T09-11 | KVM and the Android emulator | Boot a small VM; run `emulator -accel-check` |
| T09-12 | Rootless Docker setup per edition | Run hello-world as a user outside the `docker` group |
| T09-13 | VirtualBox module build and signing | Install, update the kernel, reboot, start a VM with Secure Boot on |
| T09-14 | Flatpak IDE limits | Compile, debug and reach a container from a Flatpak editor |

## 14. Source gaps

- **Licences.** Debian indexes carry no licence field, so Debian rows reuse Fedora or Arch metadata, or upstream data. Entries marked "not captured" or "unverified" need review.
- **Not read:** the Visual Studio Marketplace terms (only VSCodium's statement was used), Android emulator terms, SQL Server and mssql-tools EULAs, Google Cloud CLI terms, and the Flathub VS Code README (HTTP 503).
- **Repo ownership to confirm:** `download.vscodium.com` and `deb.tableplus.com` answered, but their status was not checked against vendor docs.
- **Fedora file lists** were read for the release repo only, not for updates.
- **`gdb-multiarch`** has no same-named package on Fedora or Arch; multi-target support in their `gdb` is not verified.
- **Container images** were checked for tag existence only, not for contents, signatures or CVEs.
- **mise versions** come from mise-versions.jdx.dev. The registry entry proves a definition exists, not that installation works.
- **No package name in the catalog:** "Markdown editors", "linters específicos" and "version manager apropiado" name no product. ghostwriter is proposed for the first; mise covers the last; the linters are left to projects and have no CSV row.
- **Section 1** rows outside the four listed in the header belong to other research areas.

## 15. Owner decisions still open

1. Editors: may a preset preselect VS Code, or should the choice screen stay neutral? Recommendation: neutral.
2. mise strict trust: accept extra prompts for content-bound trust? Recommendation: yes.
3. BUSL and SSPL tools: list with a notice, or hide by default? Recommendation: list with a notice.
4. VirtualBox: keep as Experimental, or leave out of the first release? Recommendation: leave out.

CD-1 and CD-2 settle the Copr, AUR and Debian Podman questions from the first version of this report.
