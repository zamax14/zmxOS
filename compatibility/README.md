# Compatibility matrix

**zmxOS version:** `0.1-plan`. **Checked:** 2026-12-25. **Nothing has been tested.** No row is Supported or Certified.

One CSV per research area, all with the same header, so they can be read together. There is no merged copy to keep in sync.

| File | Content | Report |
|---|---|---|
| [RES-01.csv](RES-01.csv) | Bases, kernels, libraries, channels | [RES-01](../research/RES-01-upstream-releases.md) |
| [RES-02.csv](RES-02.csv) | ISO builders, boot, Live | [RES-02](../research/RES-02-iso-build-boot.md) |
| [RES-03.csv](RES-03.csv) | Installers, storage, rescue, accessibility | [RES-03](../research/RES-03-installer-rescue.md) |
| [RES-04.csv](RES-04.csv) | Desktops, compositors, session parts, fonts | [RES-04](../research/RES-04-desktops-sessions.md) |
| [RES-05.csv](RES-05.csv) | Drivers, firmware, GPU compute, power | [RES-05](../research/RES-05-hardware-gpu.md) |
| [RES-06.csv](RES-06.csv) | Package managers, engine parts, toolkits | [RES-06](../research/RES-06-catalog-provisioning.md) |
| [RES-07.csv](RES-07.csv) | AI agents, MCP, inference, ML libraries | [RES-07](../research/RES-07-ai-tools.md) |
| [RES-08.csv](RES-08.csv) | Gaming, desktop apps, codecs | [RES-08](../research/RES-08-gaming-apps.md) |
| [RES-09.csv](RES-09.csv) | Development, containers, cloud, databases | [RES-09](../research/RES-09-dev-tools.md) |
| [RES-10.csv](RES-10.csv) | Updates, snapshots, backup, security, QA | [RES-10](../research/RES-10-security-recovery-qa.md) |
| [RES-11.csv](RES-11.csv) | Secrets, keys, quality, performance and other added utilities | [RES-11](../research/RES-11-developer-utilities.md) |

## Reading a row
- **Key:** `zmxos` + `edition` + `upstream` + `arch` + `capability_id`. The same capability may appear in two files when two areas assessed it. Levels were checked and agree; versions can differ because the channel differs.
- **Level:** `Candidate` means a plausible channel exists. `Unknown` means not enough evidence. `Experimental` needs opt-in. `Unsupported` carries its reason in `notes`.
- **Evidence:** `metadata` proves that a package is listed, not that it works.
- **Constraints:** kernel, driver, GPU ID, desktop or channel conditions. Combinations are not expanded.
- **Test ID:** the test that would raise the level. A test ID is a plan, not a result. IDs are explained in [VALIDATION.md](../planning/VALIDATION.md).

A row moves above Experimental only with a recorded run, following RESEARCH_GUIDELINES.md.

## Query example
```bash
# Everything not plainly available on Debian, with the reason
python3 -c "
import csv,glob
for f in sorted(glob.glob('compatibility/RES-*.csv')):
    for r in csv.DictReader(open(f)):
        if r['edition']=='debian' and r['level'] in('Unsupported','Experimental'):
            print(r['capability_id'],r['level'],r['notes'],sep=' | ')"
```

## Summary by edition
| Area | Debian 13.8 | Fedora 45 | Arch (2026-12-25) |
|---|---|---|---|
| Kernel | 6.12 LTS; 7.3 in backports | 7.3.11 in updates | 7.3; `linux-lts` 6.18 |
| Secure Boot on the ISO | Candidate, signed chain | Candidate, signed chain | Not in the MVP |
| Calamares | Packaged; exercised by Debian openQA | Packaged at 3.3.14; integration unproven | Not in official repositories |
| Plasma, GNOME, Sway | Candidate, older versions | Candidate | Candidate |
| Hyprland | Not offered | Not offered, retired upstream | Experimental |
| COSMIC, niri | No package | Experimental | Experimental |
| NVIDIA | Vendor APT repository, opt-in | RPM Fusion, opt-in | Official packages |
| CUDA 13.5 | Validated by NVIDIA | Only Fedora 44 validated | Not in the vendor matrix |
| ROCm, consumer GPUs | Experimental | Experimental | Experimental |
| Podman | 5.4.2, open CVE-2026-57231 | 6.2.1 | 6.2.1 |
| Steam | contrib, i386 needed | RPM Fusion Steam repository | multilib |
| Rollback | Btrfs with Snapper, restore from Live | Same | Same, plus `/boot` copy |

"Validated by NVIDIA" is the vendor's statement, not a zmxOS result.

## Project-wide constraints
1. Arch: always a full upgrade, never a partial one.
2. One container engine, display manager, secret provider and power-profile daemon is active at a time.
3. 32-bit and 64-bit graphics drivers must have the same version.
4. NVIDIA with Sway is unsupported upstream.
5. AUR and Copr entries are manual instructions, never defaults.
6. Vendor repositories need consent, a pinned key and named packages.
7. Gaming, GPU compute and AI tools do not depend on each other.
