# Open questions

Updated 2026-12-25.

## Decided by the owner (2026-12-25)
| Topic | Decision |
|---|---|
| Path | Shared layer first, then ISOs one at a time |
| First ISO | Debian 13 |
| Tiling | Sway on all editions; Hyprland Experimental on Arch only |
| Optional tools | Every tool is optional, offered during installation and in the internal catalog afterwards. Nothing optional is preselected |
| Own functions | `zmxos doctor` and the identity assistant are in the MVP |
| Physical tests | Reference hybrid laptop from a dedicated external SSD, asking each time |

## Needs the owner
None blocks phase 1 (spikes S1 to S6 and S8), which still needs its own approval. Q01 and Q02 block phase 2. The default is used for planning until answered.

| ID | Question | Default | Needed by |
|---|---|---|---|
| Q01 | Licences | GPL-3.0-or-later code, CC0-1.0 catalog, CC BY-SA 4.0 docs and art | Phase 2 |
| Q02 | Who signs packages, where they are hosted, and who keeps the key backup. OBS cannot use our key, so the choice is our own signing and hosting, or trusting OBS keys | OBS or CI builds; the owner's key signs; static hosting | Start of phase 2 (S7) |
| Q03 | Publish the layer before the first ISO? | No, internal milestone | Phase 2 |
| Q04 | Proprietary tools in the first-run list | Shown, unchecked, labelled | Phase 3 |
| Q05 | Preselect an editor? | No, neutral choice | Phase 3 |
| Q06 | Edition names; "Debian/Fedora/Arch Edition" should not be product names | Placeholders | Phase 4 |
| Q07 | ISO hosting with a payment method | Cloudflare R2 | Phase 4 |
| Q08 | Order of the second and third ISO | Arch, then Fedora | Phase 5 |
| Q09 | Fedora firewall: close ports 1025-65535 | Closed, visible toggle | Phase 6 |
| Q10 | Is a working screen reader a release gate? | No; declared limitation, keyboard navigation is a gate | Phase 4 |
| Q11 | Enrolling a module-signing key on the reference laptop | Not authorized | GPU tests |
| Q12 | Dedicated Steam test account | None; AC-G01 stays partial | Phase 7 |
| Q13 | Commercial intent, donations, paid support | None assumed; affects Arch marks and the EU Cyber Resilience Act | Before publishing |
| Q14 | Legal review of codecs, trademarks and redistribution | Required, not yet arranged | Before publishing |

## Needs evidence
| ID | Question | Settled by |
|---|---|---|
| E01 | Own adapters or mise for system packages | **Answered** by S1: own adapters |
| E02 | Accuracy of native previews | **Answered** by S2: 94 of 94 exact |
| E03 | Restore with encryption and separate `/boot` | **Answered** by S3: works on three bases |
| E04 | Fedora with Calamares and SELinux | **Answered** by S4: works, with our own boot step |
| E05 | Installer automation | **Answered** by S5: 10 of 10 |
| E06 | Build size limits and signed chain reuse | S6 |
| E07 | NVIDIA 620 on Debian with Secure Boot | T-GPU-01 |
| E08 | Phoenix1 with ROCm, no override | T-GPU-02 |
| E09 | Agent sandboxes under AppArmor and SELinux | T-AI-01 |
| E10 | GUI sessions inheriting PATH per login manager | T-RUN-01 |
| E11 | Whether a configuration-only Fedora image counts as a Remix | Written answer from Fedora |
| E12 | polkit: CVE-2026-4897 on Debian, CVE-2026-85498 on Fedora | Distro security trackers |
| E14 | One ISO, two alternative desktops | S8 |
| E13 | Unlock prompt with a non-US keyboard | T-INS-02 |
