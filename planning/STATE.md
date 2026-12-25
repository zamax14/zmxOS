# Project state

**Updated:** 2026-12-25. **Phase:** 0, research and planning. **Product code:** none. **Tests run:** none.

## Resume here
1. Read this file, [PLAN.md](PLAN.md), then [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md).
2. Open the ADR and report for the area you will touch. Do not reload every report.
3. Check that the owner approved the phase. Phase 0 approval does not cover phase 1.

## Done
- Eleven research reports and eleven matrices: [index](../research/index.md), [compatibility](../compatibility/README.md)
- Developer utilities added at the owner's request ([RES-11](../research/RES-11-developer-utilities.md)); this part has not had an independent review
- Fourteen ADRs: [index](../docs/adr/README.md). Accepted by the owner: staged path, Debian first, Sway plus Hyprland on Arch
- Plan, validation strategy, risks and open questions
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
**Phase 1, spikes S1, S2 and S3**, in disposable VMs. Needs owner approval, because it downloads images and runs VMs.
S7 opens phase 2 and needs Q02 answered first.

## Notes for the next session
- Host: KVM, QEMU, OVMF and Docker present; swtpm and xorriso absent. Use a container for tooling.
- Use Fedora repodata for versions, not `mdapi`.
- Physical tests: dedicated external SSD only, permission each time, protocol in [VALIDATION.md](VALIDATION.md).
- Git: phase 0 output is delivered through the `docs/research-and-plan` branch and its pull request.
