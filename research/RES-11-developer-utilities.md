# RES-11: Developer utilities missing from the catalog

**Requirements:** R04, R06, R07, R09, R10, R12. **Catalog:** sections 1, 3, 5, 9, 10. **Date:** 2026-12-25. **Author:** coordinator.
**Status:** complete for planning. **Nothing was installed or tested.** Matrix: [RES-11.csv](../compatibility/RES-11.csv).
**Labels:** DOC (upstream documentation), META (package index or repository metadata), INFERENCE, UNKNOWN. Sources accessed 2026-12-25.

## 1. Summary
The catalog already covered password managers, cloud command line tools, runtime managers and containers. It lacked **project secrets, local HTTPS, SSH and hardware keys, script quality and performance tools**.

1. **Add ten entries to the first catalog:** SOPS, age, mkcert, ShellCheck, shfmt, actionlint, hyperfine, perf, hardware keys, and SSH agent integration. Gitleaks was already listed and joins the first release.
2. **Add two functions of our own:** `zmxos doctor` and an identity assistant. They cover common problems that installing a package does not solve.
3. **Everything is optional** (owner decision). See section 5.
4. Three new traps: `step` and `atlas` mean other programs in some distributions, and Gitleaks now receives security patches only.

## 2. Added to the first release
| Entry | Debian 13 | Fedora 45 | Arch | Why |
|---|---|---|---|---|
| SOPS | mise | mise | 3.13.3 | Secrets encrypted inside the repository, no server |
| age | 1.2.1 | 1.3.2 | 1.4.0 | Key for SOPS |
| mkcert | 1.4.4 | 1.4.4 | 1.4.4 | Trusted `localhost` certificates |
| ShellCheck | 0.10.0 | 0.11.0 | 0.12.0 | Shell mistakes |
| shfmt | 3.8.0 | 3.15.0 | 3.14.1 | Shell format |
| actionlint | mise | mise | 1.7.12 | GitHub Actions mistakes |
| hyperfine | 1.19.0 | 1.20.0 | 2.0.0 | Command timing |
| perf | 6.12 | 7.3.11 | 7.4 | CPU profiling; follows the kernel |
| Hardware keys (libfido2, yubikey-manager) | yes | yes | yes | SSH keys that cannot be copied |
| SSH agent and prompt per desktop | yes | yes | yes | One working agent per session |
| Gitleaks | 8.16.0 | 8.30.1 | 8.30.1 | Stops a secret before commit |

All versions are META. mise installs in user scope.

**Notes**
- **mkcert:** upstream warns that `rootCA-key.pem` gives "complete power to intercept secure requests from your machine" and that it is for development only ([DOC](https://github.com/FiloSottile/mkcert)). Installing the tool and trusting its authority are therefore two separate consents, and removal must undo the trust. The key is excluded from profiles, backups offered by zmxOS and diagnostics. Its last release is from 2022: stable but quiet.
- **Gitleaks:** its README says it is "feature complete" with security patches only, and that the author moved to [Betterleaks](https://github.com/betterleaks/betterleaks) (MIT) (DOC). Keep Gitleaks now, because it is native on all three bases; reassess before phase 4. Debian's 8.16 is old.
- **SOPS or fnox:** [fnox](https://fnox.jdx.dev/) reads secrets from age files, password managers and cloud stores (DOC). It is promising, but shares its main author with mise, which is already a concentration risk (K16). SOPS first, fnox later.

## 3. Later waves
| Area | Entries |
|---|---|
| Team secrets | OpenBao, Infisical, Doppler, fnox, gopass, rbw. Vault only with a licence notice (BUSL-1.1) |
| Cloud credentials | aws-vault (the maintained ByteNess repository), Granted |
| Infrastructure | TFLint, Checkov, Infracost, Tilt, Argo CD, Flux, Dagger |
| HTTP and load | mitmproxy, Caddy, step-cli, k6, oha, WireMock |
| Databases | dbmate, Atlas community build, SQLFluff, usql, Harlequin |
| Debugging | rr, bpftrace, heaptrack, samply |
| Quality | Hadolint, yamllint, typos, Lefthook (or pre-commit, not both), TruffleHog, Betterleaks |
| Documentation and terminal | Zeal, asciinema, Glow, GitUI (or lazygit) |
| Desktop | CopyQ, espanso: Wayland behaviour must be evaluated first |

Conditions to show before installing:
- **Account or key needed:** Doppler, Infisical, Infracost ([DOC](https://www.infracost.io/docs/)).
- **Usage reports:** k6 unless disabled ([DOC](https://grafana.com/docs/k6/latest/set-up/usage-collection/)); Tilt asks at first use ([DOC](https://docs.tilt.dev/telemetry_faq.html)).
- **Edition matters:** Atlas recommends a standard build; only its Community Edition is Apache-2.0 ([DOC](https://atlasgo.io/community-edition)).

## 4. Not offered
| Tool | Reason |
|---|---|
| devenv, Devbox, pixi | Overlap with mise and uv; devenv also requires Nix ([DOC](https://devenv.sh/getting-started/)). An existing installation is respected |
| A local Vault or OpenBao server | Operating a secrets server is too much for one workstation; clients only |
| Automatic login with a security key | A mistake locks the user out. Manual guide, Experimental |

## 5. Selection rule (owner decision, 2026-12-25)
> Tools are always optional. They appear during installation and in the internal catalog of the running system.

How it is applied:
1. Nothing optional is preselected. A preset only marks boxes after the user picks it, and each box can be cleared.
2. The installer and the running system read **the same catalog**, with the same names, warnings and conflicts.
3. Skipping the step is always possible and leaves a complete system.
4. Entries needing an account, a certificate authority, a service or usage reports say so before being selected.
5. Anything installed can be removed from the same place, keeping user data unless the user decides otherwise.
6. First screen shows areas and presets; the full list is one step further, so more entries do not mean a longer installation.

Base components needed to boot, log in, connect and run `zmxos` are not optional tools and are listed as the base.

## 6. Functions of our own
### 6.1 `zmxos doctor`
Reads and explains; **changes nothing**. Runs only when called. Each result has a state, a cause and a suggested command.

| Check | Example |
|---|---|
| PATH and runtimes | Two Node versions active; a mise shim falling through to the system |
| SSH | Two agents compete; key file readable by others |
| Containers | Missing subordinate IDs; port open beyond loopback |
| GPU | Driver module missing for the next kernel; compute falls back to CPU |
| Session | Two secret providers; missing portal |
| Recovery | No recent snapshot; `/boot` almost full |
| Secrets | `.env` tracked by Git in the current repository. File contents are never shown |

Output is local, as text or JSON, and uses the same redaction as diagnostics.

### 6.2 Identity assistant
Optional, at first login or later. Steps, each skippable:
1. Git name and email, with separate identities by folder through Git's `includeIf`.
2. A new SSH key, or a hardware-backed `ed25519-sk` key. Existing keys are listed, never overwritten.
3. Commit signing with SSH through Git's `gpg.format=ssh` ([DOC](https://git-scm.com/docs/git-config)).
4. Shows the **public** key to copy. It does not sign in anywhere or upload anything.

It edits user files only after showing the change, through one include line. Private keys never leave the machine and are never exported in a profile.

### 6.3 Later
- **Project setup:** detect `mise.toml`, `devcontainer.json`, `pyproject.toml` or `package.json`, and propose tools. Repository files are untrusted input: detect only, never run.
- **Secret guard:** offer a Gitleaks pre-commit hook for a chosen repository. No global Git hook, because it would replace the user's own.

## 7. Risks
| Risk | Response |
|---|---|
| Catalog grows from about 52 to about 63 entries | Few and mostly native; the rest waits for later waves |
| Local certificate authority stolen | Separate consent, clear removal, excluded from exports |
| Identity assistant damages existing configuration | Preview, one include line, backup, T-DX-02 |
| Name collisions | Upstream URL check, T-CAT-01 |

## 8. Unknowns and tests
| Unknown | Settled by |
|---|---|
| Which package provides the SSH agent in each session, and conflicts with the desktop keyring | T-DX-02 |
| Whether mkcert removal clears system and browser trust, including Flatpak browsers | T-DX-04 |
| SOPS with age through mise on Debian and Fedora | T-DX-03 |
| Hardware key without extra device rules on each base | T-DX-02, needs a physical key |
| Licences marked "not captured" in the matrix | Read before adding each entry |

## 9. Method and gaps
Package names and versions came from the Debian trixie and backports indexes, the Fedora 45 release and updates metadata, the Arch core and extra databases, and the mise registry. Maintenance and licences came from GitHub repository data and release feeds.
GitHub limited some requests, so several licences were not captured. SOPS's own documentation was only partly readable. Vendor terms for account-based services were not reviewed.
