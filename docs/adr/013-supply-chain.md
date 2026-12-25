# ADR 013: Packages, signing and trust

**Status:** Proposed. **Requirements:** R04, R12, R13. **Gate:** spike S7. **Evidence:** [RES-10](../../research/RES-10-security-recovery-qa.md), [RES-06](../../research/RES-06-catalog-provisioning.md), [RES-02](../../research/RES-02-iso-build-boot.md).

## Decision
- One small signed repository per base with `zmxos-*` packages only. It never replaces an upstream package, and removing it leaves a working system (T-UPD-04).
- Candidate builder: Open Build Service, which lists Debian 13, Fedora 45 and Arch targets.
- **OBS cannot be the signer under this design.** Its [admin guide](https://openbuildservice.org/help/manuals/obs-admin-guide/obs-cha-security-concepts) states that external keys cannot be imported. Because the root helper trusts the signed catalog, whoever holds that key is the root of trust. Proposed: OBS (or CI) only builds; we verify, sign with our own subkey and host the repository as static files. Accepting OBS project keys is simpler and is the owner's alternative (Q02).
- Engine and catalog are separate packages; native signatures authenticate the catalog.
- One OpenPGP hierarchy: offline primary key, expiring signing subkeys, a `zmxos-keyring` package for rotation. ISOs are signed by hand after the gates pass.
- Per release: checksums, signature, package manifest, SBOM, source archive. GitHub attestations if ISOs are built there.
- Vendor repositories are opt-in, limited to named packages and pinned by full fingerprint. TLS and signature checks are never disabled.
- **AUR and Copr are never defaults.** They get manual instructions, not automation.

## Alternatives
TUF: no native client in the three managers. minisign: a second key system. OBS-signed repositories: less work, but the server holds the key.

## Consequences
- mise is not in Debian or Fedora repositories, so it needs a zmxOS package or a hash-pinned binary. S1 showed one upstream binary runs on all three bases; packaging is decided in S7.
- Some tools on Arch, such as Microsoft's VS Code build, are manual only.
- Key loss or theft is the main single-maintainer risk; rotation is rehearsed in T-SEC-02.

**Reversibility:** medium. **Pending:** account, key holder and backup (owner).
