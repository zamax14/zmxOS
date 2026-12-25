# RES-06: Catalog, provisioning engine, Control Center and profiles

| Field | Value |
|---|---|
| Research ID | RES-06 |
| Date | 2026-12-25 (access date of every URL below unless stated otherwise) |
| Status | Research complete at documentation level; decisions are proposed; nothing was tested |
| Scope | Provisioning engine, catalog format, resolver, profiles, privilege separation, UI, implementation language, delivery of zmxOS packages, adoptable projects |
| Requirements | R04, R09, R10, R14 (touches R02, R11, R12) |
| Acceptance | Gate D: AC-D01 to AC-D08 |
| Catalog | SOFTWARE_CATALOG.md section 1 (row "Gestores") and section 13 |
| Bases evaluated | Debian 13.8 trixie, Fedora 45, Arch rolling as of 2026-12-25; x86_64 only |
| Machine-readable companion | `compatibility/RES-06.csv` |

**Evidence labels.** DOC: stated by a primary source. META: seen in package metadata. INFERENCE: our reasoning. UNKNOWN: not established. **Nothing here is TESTED.**

**Metadata caveat.** Fedora versions come from mdapi, which prefers `updates-testing` when a newer build exists there. The stable Fedora 45 version may be slightly older. Section 13 marks the affected rows.

## 0. Coordinator decisions

These were supplied by the coordinator. They are recorded here and are not findings of this research.

| ID | Decision |
|---|---|
| C1 | A minimal Kirigami chooser that calls the CLI **is in the MVP**, because graphical selection in R02 is P0. The full Control Center is P1. |
| C2 | Calamares does not host the catalog. |
| C3 | Copr and AUR are never defaults. mise on Fedora comes from a zmxOS-repo package or a hash-pinned binary, decided in spike S1. |
| C4 | Spike IDs: the former T1 is **S1**, the former T2 and T3 are **S2**, the former T7 is **S7**. |

C1 replaces this research's original recommendation, which was CLI plus installer selection first and a GUI second.

## 1. Executive summary

| Question | Recommendation (proposed) | Confidence |
|---|---|---|
| Engine | Small own engine: catalog, then resolver, then thin adapters over native tools. **mise** for user-scope development tools. Ansible, Salt and PackageKit are not the core. | Medium-high; settled by S1 |
| Strongest alternative | Compile the catalog to a `mise bootstrap` configuration | Must be tried before writing adapters |
| Catalog | One TOML file per tool, JSON Schema 2020-12, compiled in CI to one JSON artifact | High |
| Resolver | Ordered rules, dependency closure, conflict checks; no SAT solver | High |
| Profile | TOML intent file plus separate JSON lock; logical IDs only; no commands | High |
| Privilege | One-shot root helper through `pkexec` with its own polkit action; takes catalog IDs, never package names or commands | Medium-high |
| UI | CLI with JSON output, plus the minimal Kirigami chooser (C1) | Medium |
| Language | Python 3.13+, stdlib-first | Medium-high |
| Delivery | OBS building deb, rpm and Arch packages | Medium; settled by S7 |

Main findings:

1. No tool reviewed combines a dependency-level preview, ownership tracking and an untrusted-input boundary. That gap is the only part worth building.
2. `mise bootstrap` changes the build-versus-adopt calculation and must be evaluated explicitly.
3. PackageKit is actively maintained but is a poor foundation here (section 2.3).
4. Arch needs its own rule: never sync the databases without a full upgrade.

## 2. Provisioning engine

### 2.1 Comparison

| Option | Debian 13 / Fedora 45 / Arch | Preview | Main problem | Verdict |
|---|---|---|---|---|
| **Native CLIs + thin adapters** | Always present | Native; quality varies (2.4) | We own three adapters plus Flatpak | **Recommended** |
| **mise bootstrap** | Not in Debian / not in Fedora / [extra 2026.12.16, 199 MB installed](https://archlinux.org/packages/extra/x86_64/mise/) (META). Upstream offers [extrepo for Debian and a COPR for Fedora](https://mise.jdx.dev/installing-mise.html) (DOC) | [`plan --json`, exit code 2 on changes](https://mise.jdx.dev/cli/bootstrap/plan.html) (DOC) | Section 2.2 | User tools now; system layer only if S1 passes |
| Ansible | core 2.19.11 / 2.22.0~b1 to 2.22.1 / 2.22.1 (META) | Check mode: [`apt`](https://github.com/ansible/ansible/blob/devel/lib/ansible/modules/apt.py), [`dnf5`](https://github.com/ansible/ansible/blob/devel/lib/ansible/modules/dnf5.py), [`pacman`](https://github.com/ansible-collections/community.general/blob/stable-14/plugins/modules/pacman.py) full; [`flatpak`](https://github.com/ansible-collections/community.general/blob/main/plugins/modules/flatpak.py) partial (DOC) | `pacman` and `flatpak` need community.general (14.1.0). Arch's full `ansible` is 545 MB, core 25 MB (META). Playbooks can run anything | Reject as runtime; fine for QA VMs |
| pyinfra 3.11.3 (2026-12-02), MIT | none / python3-pyinfra 3.10.0 / AUR 3.11.3 (META) | Not reviewed | [Depends on gevent, paramiko, pydantic and others](https://pypi.org/project/pyinfra/) (META) | Reject |
| Salt | none / 3007.13 / AUR 3008.5 (META) | Not reviewed | Fleet tool, absent from two of three official repos | Reject |
| PackageKit | 1.3.1-1+deb13u1 / 1.4.0 to 1.4.1 / 1.4.1 (META) | [`SIMULATE` transaction flag](https://github.com/PackageKit/PackageKit/blob/main/lib/pk-enum.h) (DOC) | Section 2.3 | Reject as core; leave it for Discover and GNOME Software |
| Nix / home-manager | nix 2.26.3 / 2.35.6 / 2.36.1 (META). home-manager not found in Debian, Fedora or the AUR | Not reviewed | Second package universe. home-manager says it ["may or may not work on other Linux distributions"](https://github.com/nix-community/home-manager) (DOC) | Optional catalog tool only |
| [metapac](https://github.com/ripytide/metapac) 0.10.3 | none / unofficial Copr / AUR | Asks before `clean` (DOC) | GPL-3.0-or-later; free-form hooks; `clean` removes everything undeclared | Reject; useful reference |

### 2.2 mise bootstrap in detail

mise is MIT. Its bootstrap feature declares host packages, apt sources, COPRs, files, services, firewall, dotfiles and tools in one TOML file (DOC, [bootstrap](https://mise.jdx.dev/bootstrap.html)). A secondary source reports that it left experimental status in [v2026.7.4, July 2026](https://dev.classmethod.jp/en/articles/setup-machine-with-mise-bootstrap/); we did not confirm that in upstream release notes.

**Run order (DOC):**

| Step | Part | Applies |
|---|---|---|
| 1 | settings | Hostname and timezone |
| 2 | accounts | Users and groups |
| 3 | plugins | Package-manager plugins |
| 4 | files | Files with `phase = "pre-packages"` |
| 5 | packages | apt sources, then packages from built-in managers (hooks `pre-packages`, `post-packages`) |
| 6 | files | Remaining files and directories |
| 7 | ssh | Authorized keys and client host entries |
| 8 | services | Services, except those with `requires_tools` |
| 9 | firewall | Linux or macOS firewall |
| 10 | compose | Docker Compose projects |
| 11 | repos | Git checkouts |
| 12 | dotfiles | Dotfiles |
| 13 | mise-shell-activate | Shell activation blocks |
| 14-16 | macOS defaults, agents, daemons | Not relevant here |
| 17 | linux-systemd-units | systemd user units |
| 18 | user | Login shell |
| 19 | tools | `[tools]`, then tools for other accounts |
| 20 | packages | Packages from plugins |
| 21 | settings | Settings plugins and global Git configuration |
| 22 | services | User services with `requires_tools` |
| 23 | task | The `bootstrap` task |
| 24 | final-hook | `final` hook |

This is a useful reference order for our own step graph.

**What fits us (DOC):**
- Per-manager names under one key, for example `names = { apt = "libssl-dev", dnf = "openssl-devel" }`.
- [apt sources](https://mise.jdx.dev/bootstrap/packages/apt.html) require a key **and** its full fingerprint. The key is embedded in `Signed-By`, so it is trusted only for that repository.
- `plan --json`, `status --json`, `--detailed-exitcode`, and `--unprivileged`, which never asks for sudo.
- `elevate_with` can pin the elevator, for example `run0`; `system_packages.sudo = false` forbids elevation.

**Limits (DOC, [packages](https://mise.jdx.dev/bootstrap/packages/), [dnf](https://mise.jdx.dev/bootstrap/packages/dnf.html), [pacman](https://mise.jdx.dev/bootstrap/packages/pacman.html)):**
- The package dry run prints commands, not the dependency transaction.
- On ordinary Fedora, `state = "absent"` does not remove a package. Only atomic hosts support it.
- For dnf, only COPR is declarative. Other vendor repositories need a file written through `[bootstrap.files]`. COPR is excluded as a default by C3.
- On Arch, `apply --update` is a partial upgrade unless `pacman_full_upgrade` is enabled.
- pacman runs with `--noconfirm`; it stops when a decision defaults to no, such as removing a conflicting package.
- The `prune` command removes packages the user installed directly. zmxOS must never call it.
- Elevation goes through `sudo`, then `run0`, then `doas`, from the user's process. There is no parameter-validating boundary.
- Configuration permits hooks, tasks and `exec()` templates. A mise file must therefore never be our profile format. [Safe mode](https://mise.jdx.dev/security.html) is explicitly not a sandbox for running unreviewed configuration.
- A run is "a sequence, not a transaction". The same is true of our own engine.

### 2.3 PackageKit in detail

DOC, [NEWS](https://github.com/PackageKit/PackageKit/blob/main/NEWS):

| Release | Relevant items |
|---|---|
| 1.4.1, 2026-11-20 | apt backend uses the 3.0 solver when available and marks new update dependencies as automatic; broad dnf5 progress work; stricter validation of client strings; EULAs accepted only after authorization |
| 1.4.0, 2026-09-09 | Fixes multiple vulnerabilities in the ALPM, DNF5, FreeBSD and Portage backends. Drops the old DNF backend in favour of dnf5. dnf5 no longer runs repo-remove for simulated transactions |
| 1.3.6, 2026-06-16 | apt backend cleanup; dnf5 cache-only mode when offline |
| 1.3.5, 2026-04-22 | Critical local root escalation fix. The alpm backend performs a full system upgrade on install and update |

- The 1.3.5 fix is [CVE-2026-41651](https://security-tracker.debian.org/tracker/CVE-2026-41651), a time-of-check/time-of-use race on transaction flags. Trixie is fixed in 1.3.1-1+deb13u1 (DOC).
- Remaining upstream backends include alpm, apt, dnf5, zypp, nix, portage, eopkg and freebsd (DOC).
- Arch's Discover package describes PackageKit integration as ["not recommended, use at your own risk"](https://archlinux.org/packages/extra/x86_64/discover/) (META).
- PackageKit cannot express our recipes, ownership ledger or user-scope tools (INFERENCE).

### 2.4 Machine-readable previews

| Base | Mechanism | Unprivileged? | Shows removals? | Recommendation |
|---|---|---|---|---|
| Debian | [`apt-get -s`](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) prints `Inst`, `Conf` and `Remv` lines. [JSON hooks](https://salsa.debian.org/apt-team/apt/-/blob/main/doc/json-hooks-protocol.md) 0.2 carry mode, versions, origins and `automatic` (DOC) | Yes. Locking is disabled, so state may change | Yes | Parse `apt-get -s`; use `python3-apt` 3.0.0 if parsing proves fragile |
| Fedora | `--assumeno` prints human-readable text. [`--store`](https://dnf5.readthedocs.io/en/latest/commands/replay.8.html) writes `transaction.json` **and downloads the packages** ([source](https://github.com/rpm-software-management/dnf5/blob/main/dnf5/context.cpp)). dnf5daemon [`Goal.resolve`](https://github.com/rpm-software-management/dnf5/blob/main/dnf5daemon-server/dbus/interfaces/org.rpm.dnf.v0.Goal.xml) returns typed items with action, reason, sizes and replaced packages (DOC) | `--assumeno`: yes. Others: UNKNOWN | `resolve`: yes | Preview through `python3-libdnf5` (packaged, META) or the daemon; execute with the `dnf5` CLI |
| Arch | [`pacman -Sp --print-format '%r %n %v %s'`](https://man.archlinux.org/man/pacman.8) (DOC) | Yes, without `-y` ([source](https://gitlab.archlinux.org/pacman/pacman/-/blob/master/src/pacman/util.c)) | **No** | Use it plus a separate conflict check |
| Flatpak | [`remote-info --show-commit`](https://man.archlinux.org/man/flatpak-remote-info.1) and [`update --commit`](https://man.archlinux.org/man/flatpak-update.1) (DOC) | INFERENCE: yes | Not applicable | Record the commit in the lock |

**The pacman gap.** In print mode, [pacman accepts replacements automatically and declines conflict removals](https://gitlab.archlinux.org/pacman/pacman/-/blob/master/src/pacman/callback.c), and prints only the packages to install (DOC). The adapter must compare `%H` (conflicts) and `%R` (replaces) with `pacman -Q`, then stop and ask. `pyalpm` 0.12.1 in Arch extra is the fallback (META).

**`dnf5 replay`** fails when installed packages differ from the recorded state (DOC). It suits identical machines, not portable profiles.

**dnf5daemon policy (DOC, upstream policy file).** `execute_transaction`, `execute_trusted_transaction` and `Repo.conf_write` allow retained admin authorization in an active session. `Repo.confirm_key` and `Config.override` ask every time.

### 2.5 Preexisting, zmxOS-installed or changed by the user

Native data separates explicit installs from dependencies, but not who asked:

- Debian: `apt-mark showmanual` and `showauto`. APT 3.0.4 in trixie predates the `apt history` command, which appears later in the upstream changelog.
- Fedora: [`dnf5 history info --json`](https://dnf5.readthedocs.io/en/latest/commands/history.8.html) gives a `reason` per package, and `--comment` can tag our transactions (DOC).
- Arch: `pacman -Qe`; `pacman -D --asexplicit` and `--asdeps` change the reason (DOC).

zmxOS therefore needs a small root-owned ledger, for example `/var/lib/zmxos/state.json`. It records the packages present before each run, the packages requested, the packages actually added, versions, and hashes of files written.

| Ledger | Native state now | Classification |
|---|---|---|
| Absent | Installed | Preexisting or user-installed: never remove automatically |
| Present | Same version and hash | Managed by zmxOS |
| Present | Different version | Updated externally: informational |
| Present | Configuration hash differs | Modified by the user: ask |
| Present | Missing | Removed by the user: report drift, do not silently reinstall |

Uninstall removes only the packages the ledger marks as requested. Orphaned dependencies are a separate opt-in list.

### 2.6 Adapter rules

- Use argument arrays, never a shell; set `LC_ALL=C.UTF-8`; put `--` before package names.
- Take one zmxOS lock, then rely on the native lock.
- Arch: a full `-Syu` is its own visible step. Never run `-Sy` followed by `-S`; [partial upgrades are unsupported](https://wiki.archlinux.org/title/System_maintenance) (DOC).
- Re-run the simulation immediately before applying and abort if the digest changed.
- A small race remains between simulation and execution (INFERENCE). Compare installed sets before and after, and report the measured result.

## 3. Package managers in the catalog

SOFTWARE_CATALOG.md section 1, row "Gestores".

| Manager | Debian 13 | Fedora 45 | Arch | Proposed position |
|---|---|---|---|---|
| APT/dpkg | 3.0.4 / 1.22.22, native | apt 3.3.9 packaged | apt 3.3.9 packaged | Native on Debian only. Never manage another base's root |
| DNF/RPM | dnf5 not found in stable | dnf5 5.4.6.0, rpm 6.1.1, native | dnf5 5.4.10.0 packaged | Native on Fedora only |
| Pacman | 7.0.0 packaged | 7.1.0 packaged | 7.1.0.r9, native | Native on Arch only |
| Flatpak | 1.16.6 | 1.18.2 | 1.18.6 | Optional on all three |
| Nix | 2.26.3 | 2.35.6 | 2.36.1 | Optional user tool; not an engine |
| AppImage | No manager; libfuse2t64 2.9.9 | No manager; fuse-libs 2.9.9 | No manager; fuse2 2.9.9 | Only as a hash-pinned vendor binary. [AppImages need FUSE](https://docs.appimage.org/user-guide/troubleshooting/fuse.html) (DOC) |
| Homebrew | Not in repos | Not in repos | Not in the AUR as `brew` | [Installs to its own prefix under `/home/linuxbrew`](https://docs.brew.sh/Homebrew-on-Linux) (DOC). Overlaps mise; no clear need |
| Snap | snapd 2.68.3 | snapd 2.77.1 | AUR only, 2.78 | Candidate on Debian and Fedora; not proposed for Arch |
| AUR | Not applicable | Not applicable | yay 13.1.1 and paru 2.2.1, both AUR | Never a default (C3). Packages are [user-produced and not thoroughly vetted](https://wiki.archlinux.org/title/Arch_User_Repository) (DOC) |
| Copr | Not applicable | Fedora 45 chroot exists | Not applicable | Never a default (C3) |

All versions are META. Being packaged for a foreign base does not make a manager usable there: AC-D08 forbids mixing roots.

## 4. Catalog

### 4.1 Format

| Format | For | Against | Verdict |
|---|---|---|---|
| **TOML** | Comments; `tomllib` reads it without dependencies; explicit types | Verbose deep nesting; the standard library cannot write it | **Source format** |
| YAML | Familiar | Needs PyYAML; implicit typing; anchors | Second choice |
| JSON | Universal | No comments | **Compiled artifact and lock** |
| CUE, KCL, Pkl, Dhall | Stronger constraints | CUE (Arch only, 0.16.1) and KCL not found in Debian or Fedora; Pkl not found in Debian or Arch; Dhall in Debian and Arch, Fedora not checked (META). Another language for contributors | Reject |

`python3-jsonschema` is packaged on all three bases: 4.19.2 / 4.26.0 / 4.26.0 (META). Full schema validation runs in CI. Missing IDs, cycles and asymmetric conflicts need a short cross-reference check.

### 4.2 Draft model: separate layers

Illustrative draft, not an approved contract.

| Layer | Fields |
|---|---|
| **1. Definition** (`tool`) | `schema`, `id`, `name`, `summary{en,es}`, `category`, `aliases`, `upstream`, `vendor`, `sources[{url,checked}]`, `reviewed`, `owner`, `license{spdx,url,class}`, `redistribution{allowed,evidence}`, `delivery` (iso, download, manual), `requires`, `alternatives_group`, `conflicts`, `needs{network,account,license_acceptance,login,reboot}`, `services`, `ports`, `config_paths`, `user_data_paths`, `secrets_note` |
| **2. Variant** (`variant[]`) | `edition`, `release`, `arch`, `hardware{pci_ids,min_kernel,driver}`, `method`, `scope`, `source`, `packages`, `version_constraint`, `channel`, `size_mb_estimate`, `priority`, `equivalence` (same, rebuilt, differs) |
| **3. Recipe** (inside the variant) | `enable_services`, `add_user_to_groups`, `files[{template_id,dest,mode}]`, `detect`, `verify`, `update`, `remove{keep_config,keep_data}`, `retry`, `rollback` (none, snapshot, native) |
| **4. Evidence** (`evidence[]`) | `status`, `evidence_type`, `test_id`, `last_checked`, `last_tested`, `limitations` |

**Resolution is never stored in the catalog.** Resolved versions belong to the plan and the lock.

Sources live in one shared file so each key fingerprint is reviewed once.

| `method` | Required fields |
|---|---|
| `native` | `packages` |
| `native-repo` | `packages`, `source` (URL, suite, **full fingerprint**) |
| `flatpak` | `app_id`, `remote`, `branch` |
| `user-tool` | `backend` (mise, uv, npm), `spec` |
| `vendor-binary` | `url`, `sha256`, `install_to`, `size` |
| `container` | `image@sha256:...` |

`detect` and `verify` are closed enumerations: `package_installed`, `command_version{argv,regex}`, `service_active`, `file_exists`. `argv` comes only from the signed catalog, runs without a shell and runs as the user.

### 4.3 Worked entry (illustrative)

```toml
schema = 1
id = "docker-engine"
name = "Docker Engine"
summary = { en = "Container engine and CLI", es = "Motor y CLI de contenedores" }
category = "containers"
aliases = ["docker"]
upstream = "https://docs.docker.com/engine/"
reviewed = 2026-12-25
owner = "zmxos-core"
license = { spdx = "TO-VERIFY", class = "TO-VERIFY" }
redistribution = { allowed = "unknown", evidence = "" }
delivery = "download"
alternatives_group = "container-engine"
needs = { network = true, account = false, reboot = false, login = true }
user_data_paths = ["/var/lib/docker"]

[[variant]]
edition = "debian"
release = "13"
arch = ["x86_64"]
method = "native-repo"
source = "docker-debian"
scope = "system"
packages = ["docker-ce", "docker-ce-cli", "containerd.io", "docker-buildx-plugin", "docker-compose-plugin"]
[variant.recipe]
enable_services = ["docker.service"]
verify = [{ kind = "command_version", argv = ["docker", "--version"] }]
remove = { keep_config = true, keep_data = true }
rollback = "none"

[[variant]]
edition = "fedora"
release = "45"
arch = ["x86_64"]
method = "native-repo"
source = "docker-fedora"
scope = "system"
packages = ["docker-ce", "docker-ce-cli", "containerd.io", "docker-buildx-plugin", "docker-compose-plugin"]
# same recipe as Debian

[[variant]]
edition = "arch"
release = "rolling"
arch = ["x86_64"]
method = "native"
scope = "system"
packages = ["docker"]        # buildx and compose package names not checked
equivalence = "rebuilt"      # distribution build, not from Docker Inc.
# same recipe as Debian

[[evidence]]
status = "candidate"
evidence_type = "documentation"
last_checked = 2026-12-25
```

```toml
# shared sources file
[docker-fedora]
kind = "rpm-repo"
baseurl = "https://download.docker.com/linux/fedora/$releasever/$basearch/stable"
fingerprint = "060A61C51B558A7F742B77AAC52FEB6B621E9F35"

[docker-debian]
kind = "deb822"
uris = "https://download.docker.com/linux/debian"
suites = "trixie"
components = "stable"
fingerprint = "TO-VERIFY"
```

- Docker documents [Fedora 45, that fingerprint](https://docs.docker.com/engine/install/fedora/) and [Debian 13](https://docs.docker.com/engine/install/debian/), with the package lists above (DOC). Arch extra has `docker` 29.10.2 (META).
- The Debian fingerprint and the licence were not confirmed. CI must reject any entry containing `TO-VERIFY`.

**Not expressible, on purpose:** interactive vendor installers, licence click-throughs, conditional post-install logic, kernel-module signing and AUR builds (a PKGBUILD is arbitrary code). These become `delivery = "manual"` with a link, or a reviewed adapter in the engine.

### 4.4 Reusable data

| Source | Use | Limit |
|---|---|---|
| [AppStream](https://github.com/ximion/appstream) 1.2.4, 2026-12-20 | Names, icons and descriptions of graphical applications | Not enough for CLI tools (INFERENCE) |
| Repology | CI hint for version drift | Its API failed on most requests today; never a runtime dependency. Data terms UNKNOWN |
| [extrepo-data](https://salsa.debian.org/extrepo-team/extrepo-data) | Curated Debian third-party repositories with embedded keys. `extrepo-offline-data` 1.0.6 is in trixie (META) | Debian only |

## 5. Resolver, plan and lock

A solver is not needed. The catalog decides which variant; apt, dnf5 and pacman decide which versions.

1. Validate the input and the catalog digest.
2. Expand presets, then the dependency closure. A cycle is an error.
3. Filter variants by edition, release, architecture and hardware.
4. Choose by user pin, then `priority`, then ID. Ties are a CI error.
5. Check `conflicts` and exclusive groups. A missing variant yields a report with alternatives, never a substitution.
6. Sort topologically with ID as tie-break: sources, full upgrade (Arch), native packages, Flatpak, services and files, user tools, verification.
7. Ask each native manager for its preview and attach it.

Illustrative plan, canonical JSON with sorted keys:

```json
{"plan_schema": 1, "catalog_digest": "sha256:...",
 "target": {"edition": "fedora", "release": "45", "arch": "x86_64"},
 "inputs_digest": "sha256:...",
 "steps": [
   {"n": 1, "op": "repo.add", "source": "docker-fedora", "scope": "system"},
   {"n": 2, "op": "pkg.install", "tool": "docker-engine", "packages": ["docker-ce"], "because": ["profile"]}],
 "native_preview": {"install": [], "upgrade": [], "remove": [], "download_bytes": 0},
 "warnings": [], "plan_digest": "sha256:..."}
```

AC-D02 determinism holds for the logical plan given the same catalog and target. The native preview also depends on repository metadata, so it carries a metadata timestamp and its own digest.

**Lock:** catalog digest, edition and release; per tool the variant, exact version, repository, and SHA-256 or Flatpak commit. User tools delegate to the lockfiles of mise and uv. The lock is an audit record, not a promise: old versions leave normal mirrors, so exact rebuilds would need distribution archives (INFERENCE).

## 6. Profiles

Illustrative:

```toml
profile_schema = 1
name = "my-backend"
kind = "user"                 # official | user | community
extends = ["official:backend"]
[tools]
docker-engine = {}
nodejs = { version = "24", scope = "user" }
[desktop]
choice = "kde"
[dotfiles]
manager = "chezmoi"
repo = "https://example.org/me/dotfiles.git"
[options]
on_missing = "report"
```

| Precedent | Take | Avoid |
|---|---|---|
| [archinstall](https://github.com/archlinux/archinstall) 4.5 | Credentials in a separate, optionally encrypted file (DOC) | Device paths in a portable file |
| [winget configure](https://learn.microsoft.com/en-us/windows/package-manager/configuration/) | Schema plus assertions checked first (DOC) | Trust that rests on the user reading the file |
| [Brewfile](https://docs.brew.sh/Brew-Bundle-and-Brewfile) | A `check` command (DOC) | A profile that is executable code |
| mise.toml | Per-manager names, trust prompt | Hooks and `exec()`. Default trust is [bound to the path, not the content](https://mise.jdx.dev/security.html) (DOC) |
| [BlueBuild modules](https://github.com/blue-build/modules) | Typed modules | Arbitrary repository URLs |
| home-manager | Declarative user environment | Nix as a prerequisite |
| devcontainer.json | Lockfile idea | Its lockfile specification could not be retrieved in this session |

**Untrusted import rules**

- Size limit, strict schema, unknown keys rejected.
- Only catalog IDs. The dotfiles repository is the only URL.
- `extends` accepts official presets only.
- A profile cannot add sources, keys, hooks or package names. It may request a tool from a third-party source, and each source still needs local consent.
- Import always ends at a displayed diff.

**Secrets.** Export uses an allowlist, so only known fields leave the machine; a pattern scan is the second check. SSH keys, tokens, hostnames, usernames and serial numbers have no field to live in.

**Dotfiles.** Delegate to chezmoi (MIT). It is 2.75.0 in Fedora and Arch, but absent from Debian stable (testing has 2.74.1) (META). Trixie needs mise or a verified binary. chezmoi repositories can contain scripts (DOC), so warn, never run it as root, and keep dotfiles as a separate confirmation.

**Migrations.** Integer schema version, one pure function per step, original file kept, newer versions refused with a clear message.

## 7. Privilege separation

| Option | Boundary | Cost | Verdict |
|---|---|---|---|
| **`pkexec` helper with its own action** | [Fixed path, minimal environment, `PKEXEC_UID`](https://github.com/polkit-org/polkit/blob/main/docs/man/pkexec.xml) (DOC). It does **not** validate arguments, so the helper must | One program and one policy file | **MVP** |
| D-Bus activated helper | Typed messages, per-method actions, progress signals | Service, bus policy and caller tracking. CVE-2026-41651 shows how flag state can go wrong | Later, only if needed |
| `sudo` | Terminal-oriented | No per-action description | CLI fallback |
| [`run0`](https://www.freedesktop.org/software/systemd/man/latest/run0.html) | No setuid; polkit; generic `manage-units` action (DOC) | Grants arbitrary root commands | Not a boundary |

Helper contract:

- stdin takes one JSON object: action, catalog tool IDs, options and the expected `plan_digest`.
- It loads the root-owned catalog itself, **recomputes the plan**, and refuses on a digest mismatch.
- It accepts no package names, URLs or paths.
- It emits JSON Lines for progress, then exits. Nothing runs while idle.
- It uses `auth_admin`, not `auth_admin_keep`. The pkexec manual warns about retained authorization combined with unvalidated input.
- User-scope steps (mise, uv, npm, `flatpak --user`, chezmoi) run in the calling process and refuse UID 0.
- The installer calls the same helper directly against the target root.

**polkit status** (META and DOC):

| Edition | Version | [CVE-2026-4897](https://security-tracker.debian.org/tracker/CVE-2026-4897), local denial of service | [CVE-2026-85498](https://security-tracker.debian.org/tracker/CVE-2026-85498), denial of service introduced by that fix |
|---|---|---|---|
| Debian 13 | 126-2 | Vulnerable; Debian rates it minor, no advisory planned | Not affected |
| Fedora 45 | 127-5 | [Patched in the package](https://src.fedoraproject.org/rpms/polkit/blob/f45/f/polkit.spec) | UNKNOWN; no fix is named in the patch list |
| Arch | 128 | [Fixed upstream](https://github.com/polkit-org/polkit/blob/main/NEWS.md) | Fixed upstream |

Neither issue is described as privilege escalation.

## 8. User interface

| Toolkit | Debian / Fedora / Arch | Accessibility and look | Verdict |
|---|---|---|---|
| **Qt6/QML + Kirigami** | 6.13.0 / 6.30.0 / 6.33.0 (META) | Native on KDE, usable elsewhere (INFERENCE). Same toolkit family as Calamares | **MVP chooser (C1)** |
| GTK4/libadwaita | 1.7.6 / 1.10.0 / 1.10.0 (META) | Native on GNOME, distinctly GNOME elsewhere (INFERENCE) | Alternative if GNOME becomes the default |
| Tauri | CLI absent from Arch repos (META) | Web stack | Reject |
| Slint 1.19.1 | Not found in the three repos (META) | Linux screen-reader support UNKNOWN | Reject |
| Flutter | Debian testing only (META) | Not reviewed | Reject |
| iced 0.14.0 / COSMIC | cosmic-session not in Debian (META) | Screen-reader support UNKNOWN | Reject |
| Cockpit | 337 / 368 / 375 (META) | Browser UI; its updates page needs [PackageKit or dnf5daemon](https://github.com/cockpit-project/cockpit/blob/main/pkg/packagekit/manifest.json) (DOC) | Optional for servers |
| TUI (Textual) | **2.1.2** / 8.1.1 / 8.2.8 (META) | Wide version gap; weak for screen readers (INFERENCE) | Skip |

PySide6 is packaged as 6.8.2.1 / 6.12.1 / 6.12.1 (META). Kirigami ranges from 6.13 to 6.33, so the chooser must be written against the Debian version.

**MVP surfaces (C1).** The CLI offers `plan`, `apply`, `status`, `export` and `import` with `--json`. The Kirigami chooser covers category browsing, selection, conflicts, the plan and progress, and calls the CLI for every decision. It must not be presented as the full Control Center until it covers the R09 list.

**Calamares (C2).** Its [`netinstall` module](https://github.com/calamares/calamares/blob/calamares/src/modules/netinstall/netinstall.conf) reads a YAML list of groups and packages (DOC). It cannot show our conflicts or previews, which supports C2. Calamares is 3.3.14 in Debian and Fedora and AUR-only on Arch at 3.4.2 (META).

**Launch, do not rebuild:** Discover or GNOME Software for browsing applications, KDE or GNOME settings, firmware updaters, partition tools and printer settings. zmxOS builds only selection, plan and diff, drift, profiles and driver recommendation.

## 9. Language and delivery

| | Python | Go | Rust |
|---|---|---|---|
| Native bindings | `python3-apt`, `python3-libdnf5`, `pyalpm` | Not reviewed | `rust-apt` 0.12.0, `alpm` 5.0.2 (META) |
| Toolchain, Debian / Fedora / Arch | 3.13.5 / 3.15.0 / 3.14.10 | 1.24 / 1.27.1 / 1.27.5 | 1.85.1 / 1.100.1 / 1.100.1 |
| Packaging | One pure package per base | Static binary, vendoring | Static binary, vendoring |
| Startup (INFERENCE) | Slowest, adequate here | Fast | Fast |
| Edit and test cycle (INFERENCE) | Shortest | Good | Slowest |

**Proposed: Python.** The work is parsing, set logic and running commands. Rules: target 3.13; standard library only in the root helper; type checking in CI. Go is the credible second choice if a single static binary matters more.

| Delivery | Finding | Verdict |
|---|---|---|
| **OBS** (build.opensuse.org) | Offers [Debian 13, Fedora 45 and Arch targets](https://build.opensuse.org/public/distributions). A live project publishes [Fedora_45, Debian_13 and Arch, the latter with `.sig` files](https://download.opensuse.org/repositories/openSUSE:/Tools/) (DOC). [Provided to the free-software community, with a list of disallowed software](https://build.opensuse.org/code_of_conduct) (DOC) | **Preferred**, free code only; S7 |
| Copr | [Fedora 45 chroot, no Debian or Arch](https://copr.fedorainfracloud.org/api_3/mock-chroots/list) (DOC) | Not a default (C3) |
| Self-hosted signed repository | Full control of keys and URL; more key handling | Plan B |

Ship the engine and the catalog as **separate packages**, so catalog fixes do not need an engine release. Native package signatures then authenticate the catalog without a new update channel.

## 10. Adopt or extend

1. **mise:** adopt for user tools. S1 decides whether it also drives system packages and how Fedora receives it (C3).
2. **chezmoi:** adopt for dotfiles.
3. **extrepo-data:** adopt as a review reference.
4. **Omarchy, BlueBuild, archinstall:** design references; each is tied to one base or image model.
5. **Ansible:** adopt for test-VM setup only.

## 11. Risks, licences

| Risk | Mitigation |
|---|---|
| Catalog upkeep outgrows one maintainer | Start with about 25 tools; CI checks that packages exist; stale entries return to Unknown |
| Native output changes | Recorded fixtures per base; nightly Arch job; bindings as fallback |
| Third-party key rotation blocks installs | Allow a list of fingerprints; fail closed; ship through a catalog update |
| mise moves fast and is absent from Debian and Fedora | Narrow feature set; pinned tested version; keep it replaceable |
| Partial failure mid-run | Ledger per step; safe re-run; state clearly that only a snapshot is rollback |
| Preview differs from the result | Re-simulate, compare digests, report the measured difference |
| Kirigami version spread across editions | Develop against Debian's 6.13; test all three |

**Licences (META, DOC):** mise, chezmoi, Textual, pyinfra and jsonschema are MIT. PackageKit, dnf5 and pacman are GPL-2.0-or-later. Qt is offered under LGPL-3.0 and GPL-3.0; Kirigami lists LGPL-2.0 and LGPL-3.0. libadwaita and Flatpak are LGPL-2.1-or-later. Ansible and metapac are GPL-3.0-or-later. Running a GPL command as a separate process does not normally affect our licence choice, but importing GPL bindings might; review that before adopting bindings (INFERENCE, not legal advice).

## 12. Unknowns and proposed tests

All tests are proposed, for disposable VMs only. None has been run.

| ID | Former | Question | Method and pass condition |
|---|---|---|---|
| **S1** | T1 | Own adapters or mise? How does Fedora get mise? | Drive 10 tools on three bases both ways. Choose mise if preview, removal and ownership are acceptable with materially less code. Compare a zmxOS-repo package with a hash-pinned binary |
| **S2** | T2, T3 | Do previews match results, including pacman conflicts? | 30 selections per base; compare the preview with the installed-set difference. Zero unreported removals. Install a conflicting package on Arch; the plan must name the removal |
| **S7** | T7 | Does OBS deliver to all three bases? | Publish one package; verify signature, upgrade and removal on each |
| RES06-T4 | T4 | libdnf5 bindings and daemon | Resolve as non-root on stock Fedora 45; record whether the daemon is preinstalled |
| RES06-T5 | T5 | Helper hardening | Fuzz stdin, swap the plan after preview, race two calls. No unauthorized action |
| RES06-T6 | T6 | Hostile profiles | Path traversal, huge files, unknown keys, shell metacharacters. No execution or network access |
| RES06-T8 | T8 | Offline apply | Install from local repositories with the network off |
| RES06-T9 | T9 | GUI accessibility | Kirigami chooser with Orca and keyboard only, on KDE and GNOME |

### Decisions still open for the owner

1. Is depending on mise acceptable, given that zmxOS would have to supply it on Fedora and add a repository on Debian?
2. Project licence, which affects whether GPL bindings can be used.
3. Where packages are published (OBS or own domain) and who holds the signing key.
4. AUR and Copr: C3 excludes them as defaults. May they be offered as explicit opt-in, or only as manual instructions?
5. Default desktop, which affects how native the Kirigami chooser looks.

## 13. Versions evaluated

META. An asterisk marks a Fedora version that mdapi reported from `updates-testing`.

| Component | Debian 13 | Fedora 45 | Arch |
|---|---|---|---|
| apt / python-apt | 3.0.4 / 3.0.0 | 3.3.9* / 3.1.0 | 3.3.9 / 3.1.0 |
| dnf5 / python3-libdnf5 | not found | 5.4.6.0* | 5.4.10.0 / no separate package found |
| dnf5daemon-server | not checked | 5.4.6.0* | no separate package found |
| pacman / pyalpm | 7.0.0 / not found | 7.1.0 / not found | 7.1.0.r9 / 0.12.1 |
| flatpak | 1.16.6 | 1.18.2* | 1.18.6 |
| PackageKit | 1.3.1-1+deb13u1 | 1.4.0* (package source has 1.4.1) | 1.4.1 |
| polkit | 126-2 | 127-5 | 128 |
| systemd | 257.13 | 262.3* | 263 |
| Python | 3.13.5 | 3.15.0* | 3.14.10 |
| jsonschema | 4.19.2 | 4.26.0 | 4.26.0 |
| Kirigami | 6.13.0 | 6.30.0* | 6.33.0 |
| libadwaita | 1.7.6 | 1.10.0* | 1.10.0 |
| PySide6 | 6.8.2.1 | 6.12.1 | 6.12.1 |
| Textual | 2.1.2 | 8.1.1 | 8.2.8 |
| Discover / GNOME Software | 6.3.6 / 48.3 | 6.8.1* / 51.0* | 6.8.4 / 51.1 |
| Cockpit | 337 (375 in backports) | 368* | 375 |
| Calamares | 3.3.14 | 3.3.14 | AUR 3.4.2 |
| mise | extrepo | COPR 2026.12.18 | 2026.12.16 |
| chezmoi | testing only, 2.74.1 | 2.75.0 | 2.75.0 |
| uv | not found | 0.12.19* | 0.14.0 |
| nix | 2.26.3 | 2.35.6 | 2.36.1 |

Installed sizes on Arch: PySide6 54.6 MB, qt6-declarative 142.8 MB, Kirigami 7.7 MB, GTK4 56.7 MB, libadwaita 5.5 MB, Python 77.6 MB, PackageKit 3.5 MB, chezmoi 44 MB, mise 198.8 MB, Textual 10.5 MB.

## 14. Source gaps

- **Repology:** the API failed for most queries. Package versions came from distribution services instead. Its data terms were not read.
- **PackageKit polkit policy:** not retrieved, so its default authorizations are not stated here.
- **Debian Docker key fingerprint:** not confirmed.
- **OBS:** the list of disallowed software, limits and signing details were not read.
- **devcontainer lockfile specification, iced and Slint accessibility:** no current primary source was retrieved.
- **dnf5daemon default installation on Fedora 45:** UNKNOWN.
- **mise experimental status:** the graduation claim has only a secondary source.
- **Homebrew support tiers and Snap confinement on each base:** not reviewed.
- **Stable Fedora 45 versions:** rows marked with an asterisk need a check against the stable repositories.
