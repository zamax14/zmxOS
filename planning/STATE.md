# Project state

**Updated:** 2026-12-25. **Phase:** 1, spikes. **Product code:** none. **Tests run:** spikes S1 to S5 in VMs, all concluded.

## Resume here
1. Read this file, [PLAN.md](PLAN.md), then [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md).
2. Open the ADR and report for the area you will touch. Do not reload every report.
3. Check what the owner approved. S1 to S5 were approved and are done; S6 onwards is not approved yet.

## Done
- Eleven research reports and eleven matrices: [index](../research/index.md), [compatibility](../compatibility/README.md)
- Developer utilities added at the owner's request ([RES-11](../research/RES-11-developer-utilities.md)); this part has not had an independent review
- Fourteen ADRs: [index](../docs/adr/README.md). Accepted by the owner: staged path, Debian first, Sway plus Hyprland on Arch
- Plan, validation strategy, risks and open questions
- Spikes S1, S2, S3: own adapters chosen, previews exact, encrypted restore works ([SPK-01](../research/SPK-01-phase1-s1-s3.md)). ADR 006 and 007 accepted through their gates; not independently reviewed
- Spikes S4, S5: Fedora installs and boots with SELinux and Secure Boot; other-disk bug reproduced and fixed by the patch; installer automation 10 of 10 ([SPK-02](../research/SPK-02-phase1-s4-s5.md)). ADR 014 accepted; ADR 004 waits for T-INS-02
- Independent review: 24 findings (2 blockers), all addressed in the text on 2026-12-25. The fixes were not re-reviewed by a second agent

## Gate A
| Criterion | State |
|---|---|
| AC-A01 Coverage | Met for planning; gaps listed in the research index |
| AC-A02 Versions and matrix | Met; all levels are Unknown, Candidate, Experimental or Unsupported |
| AC-A03 ADRs and contracts | Met as proposals; contracts are named, their schemas are phase 2 work |
| AC-A04 Plan and traceability | Met |
| AC-A05 No implementation or release | Met; checks were read-only queries |

Final approval of Gate A belongs to the owner.

## Next action
**Spikes S6 (ISO build and signed boot chain) and S8 (one ISO, separate desktops).** They need owner approval. T-INS-02 (non-US keyboard at unlock) can also be tried early with the S4 setup, since it blocks encryption.
S7 opens phase 2 and needs Q02 answered first.

## Notes for the next session
- Host: KVM, QEMU, OVMF and Docker present; swtpm and xorriso absent. Use a container for tooling.
- Use Fedora repodata for versions, not `mdapi`.
- Physical tests: dedicated external SSD only, permission each time, protocol in [VALIDATION.md](VALIDATION.md).
- Git: phase 0 output is delivered through the `docs/research-and-plan` branch and its pull request.
