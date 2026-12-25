# Risk register

Updated 2026-12-25. Levels are the coordinator's judgement, not measurements.

| ID | Risk | Level | Response | Signal |
|---|---|---|---|---|
| K01 | Installer damages a disk the user did not select | Critical | Calamares patch 2568; reduced modes; T-INS-03 blocks every release and must fail unpatched | Any decoy-disk change |
| K02 | One maintainer, three bases | High | Staged ISOs; editions release independently; no own kernel, mirror or rebuilds | Gates skipped or overdue |
| K03 | Rollback promised but the kernel does not match | High | Snapshot carries its own `/boot` copy on Arch; matching kernel restored or refused; T-REC-01, T-REC-02 | Failed boot after restore |
| K04 | Signing key lost or stolen | High | Offline primary, revocation certificate, rehearsed rotation | T-SEC-02 failure |
| K05 | Root helper accepts hostile input | High | IDs only, plan recomputed, fuzzing, independent review | T-SEC-03 failure |
| K06 | Fedora installer integration fails (S4 passed in a VM) | Medium | Early spike S4; native installer as fallback for that edition | S4 result |
| K07 | Debian Podman 5.4.2 vulnerable (CVE-2026-57231) | High | Digest-pinned images, clean environment, warning, recheck before release | Debian tracker |
| K08 | Kernel update breaks NVIDIA | High | Previous kernel kept; module check before default; T-GPU-01 | Missing module |
| K09 | Third-party package or registry compromise | High | Closed method list, digests, no AUR/Copr defaults, delay on new releases | Advisory feeds |
| K10 | Catalog goes stale | Medium | Small first wave; CI existence checks; stale rows drop to Unknown | CI report |
| K11 | Arch breaks between ISO and first update | Medium | News gate, snapshot, weekly test, ALA recovery | Weekly job |
| K12 | Installer not accessible | High | Fix keyboard navigation upstream before claiming it; state Orca limits | T-INS-06 |
| K13 | Trademark breach | Medium | Neutral edition names, Fedora Remix rules, CI check for branded packages | Release review |
| K14 | Codecs or proprietary files redistributed without rights | Medium | Licence report per ISO; legal review before publishing | T-SEC-05 |
| K15 | Secure Boot 2011/2023 certificate transition | Medium | Dual-signed shims while available; test both firmware types | T-ISO-02 |
| K16 | mise depends on one main author | Medium | Keep standard version files; replaceable backend | Release cadence |
| K17 | First-boot provisioning looks like a failure | Medium | Usable base first, clear progress, skip and resume | T-FLT-03, user tests |
| K18 | Shared hosted CI too small or changes rules | Medium | Same suite runs locally | S6 |
| K19 | Upstream end of support during development | Medium | Release data in configuration; tests start at freeze or beta | Release calendars |
| K21 | Disk unlock prompt ignores the chosen keyboard layout (Calamares #2383) | High | Encryption not offered until T-INS-02 passes with a Spanish layout | T-INS-02 |
| K22 | Pinned Calamares does not build against the newer KPMcore in Arch and Fedora updates | Medium | Backport upstream support; build test in S4/S5 | Build failure |
| K23 | Physical tests write to the laptop's firmware settings | High | Suppress firmware writes in test builds; compare firmware state before and after; ask first | Any variable changes |
| K24 | Installer fails or crashes with existing LUKS partitions or unusual firmware entries (#2517, #2426, #2389) | High | Release conditions in ADR 004 | T-INS-03, S4 |
| K25 | Build service holds the signing key that the root helper trusts | High | Sign outside the build service, or accept and document (Q02) | S7 |
| K26 | Local certificate authority (mkcert) stolen or left behind | Medium | Separate consent, excluded from exports, removal tested | T-DX-04 |
| K27 | Identity assistant damages Git or SSH settings | Medium | Preview, one include line, never overwrite keys | T-DX-02 |
| K20 | Documentation read as proof | Medium | Levels capped at Experimental until tested | Matrix check |
