# ADR 002: Shared layer first, ISOs one at a time

**Status:** Accepted by the owner on 2026-12-25 for the staged path and Debian as the first ISO. The order Arch, then Fedora, is Proposed.
**Requirements:** R01, R13, R14. **Evidence:** [RES-01](../../research/RES-01-upstream-releases.md), [RES-02](../../research/RES-02-iso-build-boot.md), [RES-03](../../research/RES-03-installer-rescue.md).

## Context
Three editions, one maintainer. Projects studied show that costs come from owning packages, kernels, mirrors and variants.

## Decision
1. Build the catalog, engine and profiles once and prove them on stock Debian, Fedora and Arch virtual machines.
2. Ship the Debian ISO, then Arch, then Fedora, each only after its gates pass.
3. Spike the Fedora installer integration early, because it carries the most unknowns, even though it ships last.

The layer is an internal milestone. Publishing it to users is an open owner decision.

## Alternatives
- **One ISO first:** a visible product sooner, but the contract would be shaped by one base.
- **Three ISOs in parallel:** triples installer failures and test load.
- **Layer only, no ISO:** does not meet AC-B01 or R02; the three ISOs remain the goal.

## Why Debian first
Reusable signed boot chain, Calamares exercised by Debian's own openQA, and the slowest-moving base. The price is an older desktop, NVIDIA drivers from the vendor's repository and an open Podman CVE.

**Reversibility:** high for the order of the second and third ISO.
