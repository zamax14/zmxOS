# ADR 008: Declarative TOML catalog and profiles

**Status:** Proposed. **Requirements:** R04, R10, catalog section 13. **Tests:** AC-D01 to D05, T-SEC-03. **Evidence:** [RES-06](../../research/RES-06-catalog-provisioning.md).

## Decision
**Catalog.** One TOML file per tool, validated with JSON Schema and compiled in CI to one signed JSON artifact. Four separate layers: definition, per-edition variant, recipe, evidence. Resolved versions are never stored there.

- Install methods are a closed list: `native`, `native-repo` (with full key fingerprint), `flatpak`, `user-tool`, `vendor-binary` (with SHA-256), `container` (with digest).
- **No script field.** What this cannot express is `manual` with a link, or a reviewed adapter in the engine.
- Identify tools by upstream URL, never by package name: several names collide across distros (for example `act` and `task`).

**Profile.** TOML with logical IDs, constraints, desktop and options. It cannot add sources, keys, hooks, package names or commands. Unknown keys are rejected and every import ends at a displayed diff. A missing tool is reported, never substituted.

**Lock.** Separate JSON audit record with exact versions and hashes. It is not a promise of exact rebuild.

**Export** uses an allowlist, followed by a secret scan. Dotfiles are delegated to chezmoi behind a separate confirmation, because its repositories can contain scripts.

## Alternatives
YAML needs a dependency and has implicit typing. CUE, KCL and Pkl are not packaged on every base. Using mise files as profiles would import executable hooks.

## Consequences
Vendor installers with interactive steps cannot be automated. That limit is deliberate.

**Reversibility:** medium; integer schema versions with one migration function per step.
