# RES-07: AI tools and local inference

| Field | Value |
|---|---|
| Research ID | RES-07 |
| Scope | Coding agents, MCP, AI frameworks, local inference, small models, ML Python stack |
| Requirements | R06 |
| Acceptance criteria | AC-F04, AC-F05 (AC-F03 for GPU proof only) |
| Catalog | SOFTWARE_CATALOG.md section 6 |
| Date | 2026-12-25; every source below was accessed on this date |
| Status | Desk research complete. **Nothing was installed or tested.** |
| Bases | Debian 13.8, Fedora 45, Arch rolling at 2026-12-25, x86_64 |
| Main versions evaluated | Codex 0.180.0, Claude Code 2.1.352 stable / 2.1.358 latest, OpenCode 2.6.7, Hermes Agent 1.1.1, Ollama 0.40.26, llama.cpp 1.2.0, vLLM 0.36.0, PyTorch 2.16.0 |
| Matrix | [compatibility/RES-07.csv](../compatibility/RES-07.csv) |

Labels: **DOC** documented by a primary source. **META** seen in package, registry or repository metadata. **INFERENCE** our reasoning. **UNKNOWN** not established.

## 1. Summary

1. **Nothing from this area goes on an ISO.** Agents are opt-in user tools offered after installation. No token, account, accepted term or model weight is ever shipped.
2. **Use a signed package channel where one exists.** Claude Code has Anthropic's signed apt and dnf repos. Codex and OpenCode are in Arch `extra`. Elsewhere, use a vendor artifact pinned by version and digest. AUR is never a default source.
3. **Identities are resolved.**
   - OpenCode is `anomalyco/opencode`. Its npm package is now `@opencode/cli`; `opencode-ai` is stale.
   - Hermes Agent is `NousResearch/hermes-agent`, an agent application and not the Hermes model weights.
4. **Isolation differs sharply between agents.** Codex sandboxes commands by default. Claude Code's sandbox is off by default. OpenCode has none. The consent screen must state this.
5. **Three catalog candidates changed state.** Gemini CLI lost free, Pro and Ultra access on 2026-06-18. Roo Code is archived. Continue is unmaintained.
6. **Local inference starts with Ollama and llama.cpp**, on loopback, with services disabled until chosen.
7. **ML work uses uv-managed Python 3.12 or 3.13 per project**, not system Python.
8. **LiteLLM shipped malware twice in 2026**, which supports keeping frameworks in locked project environments.

## 2. Required agents

### 2.1 Identity

| Tool | Owner and repo | Traps |
|---|---|---|
| Codex CLI | OpenAI, `openai/codex` | None found |
| Claude Code | Anthropic, `anthropics/claude-code` | The public repo is not an open source licence grant |
| OpenCode | `anomalyco/opencode`; `sst/opencode` redirects to it (META) | npm `opencode-ai` stopped at 1.19.6 on 2026-11-17. `opencode-ai/opencode` is a different project, archived since 2025-09 |
| Hermes Agent | Nous Research, `NousResearch/hermes-agent`; `hermes-agent.nousresearch.com` redirects to `hermesagent.com` (META) | PyPI `hermes-agent` stopped at 0.19.0 in July 2026 and is not in the current install docs |

### 2.2 Channels, integrity and licence

| | Codex | Claude Code | OpenCode | Hermes |
|---|---|---|---|---|
| Version (META) | 0.180.0, 2026-12-23 | stable 2.1.352; latest 2.1.358, 2026-12-24 | 2.6.7, 2026-12-22 | 1.1.1, 2026-12-24 |
| Licence | Apache-2.0 | Proprietary, Anthropic terms | MIT | MIT |
| Native installer target | `~/.local/bin`, files under `~/.codex/packages` | `~/.local/bin`, files under `~/.local/share/claude` | `~/.opencode/bin` | `~/.hermes` |
| Installer integrity | SHA-256 from release metadata | SHA-256 manifest signed with GPG | No checksum step seen in the part of the script that was read | Git checkout over HTTPS; pinned SHA-256 for the bundled uv |
| Vendor apt/dnf | None documented | Signed `stable` and `latest` repos | None for the CLI | None for desktop Linux |
| npm | `@openai/codex`, SLSA provenance | `@anthropic-ai/claude-code`, no provenance seen | `@opencode/cli`, SLSA provenance | None |
| Arch | `extra/openai-codex` 0.180.0 | AUR only | `extra/opencode` 2.6.7 | AUR only |
| Stated Linux support | Ubuntu 20.04+, Debian 10+ | Ubuntu 20.04+, Debian 10+, plus a dnf repo for Fedora | CPU with SSE4.2 and POPCNT | AppImage: glibc 2.35+ on x86_64, 2.38+ for its CUDA/ROCm engines |
| glibc floor | UNKNOWN | `libc6 >= 2.17` in the .deb (META) | UNKNOWN | As above |
| Size | 402 MB installed on Arch | 164 MB package, 312 MB installed | 267 MB installed on Arch | AppImage about 1.9 GiB; source install not measured |

Notes:

- Claude Code signing key fingerprint: `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE` (DOC).
- npm 12 skips install scripts, which breaks a plain Claude Code npm install (DOC). OpenCode's npm package also has a postinstall script (META), so it is probably affected too (INFERENCE).
- Checksums fetched from the same host as the binary protect against corruption, not against a compromised publisher (INFERENCE).
- The Hermes source installer may use `sudo` to install `libatomic`, and it offers a background gateway service. Flags exist to decline: `--no-gateway-service`, `--skip-browser`, `--skip-computer-use`, `--non-interactive` (DOC, from the script text).

Sources: [Codex CLI](https://learn.chatgpt.com/docs/codex/cli.md), [Codex requirements](https://raw.githubusercontent.com/openai/codex/main/docs/install.md), [Claude Code setup](https://code.claude.com/docs/en/setup.md), [Claude Code install troubleshooting](https://code.claude.com/docs/en/troubleshoot-install.md), [OpenCode](https://github.com/anomalyco/opencode), [Hermes installation](https://hermesagent.com/docs/getting-started/installation.md), [Hermes installer](https://hermesagent.com/install.sh).

### 2.3 Redistribution

- **Claude Code:** preinstalling or running it in a product requires agreeing to Anthropic's Commercial Terms. The binary must stay unmodified, no authentication method may be removed, and each user signs in with their own credentials. Plain-text mention of the name is allowed; the logo is not ([DOC](https://code.claude.com/docs/en/legal-and-compliance.md)). Setting up Anthropic's repo at the user's request ships no binary. Whether that falls outside the clause is our reading (INFERENCE) and an owner decision.
- **Codex, OpenCode, Hermes:** their licences allow redistribution with notices kept. Trademark rules were not reviewed (UNKNOWN).

### 2.4 Updates, authentication, cost and telemetry

| | Codex | Claude Code | OpenCode | Hermes |
|---|---|---|---|---|
| Self-update | Startup check; `check_for_update_on_startup` | Native installs update in the background; apt and dnf installs do not | `update` defaults to `notify`; also `disable`, `auto` | `hermes update`; the AppImage has its own updater |
| Avoid conflict with a package manager | Turn the check off | apt/dnf, or `DISABLE_UPDATES=1` for full control | Set `update` to `disable` | Do not mix source install and AppImage |
| Authentication | ChatGPT login or API key | Paid Claude plan, Console, Bedrock, Google Cloud, Foundry | Per provider with `/connect` | Nous Portal or provider keys |
| Cost | Plan credits or API usage | The free claude.ai plan is excluded | Depends on provider | Depends on provider |
| Telemetry | On; `[analytics] enabled = false` | Metrics on; `DISABLE_TELEMETRY=1` and `DISABLE_ERROR_REPORTING=1` | OTLP export only when configured; anything else UNKNOWN | Shared metrics off; collection and sending are separate opt-ins |
| Uninstall | Remove the package or standalone files | Documented per channel | `opencode uninstall --dry-run` | `hermes uninstall --dry-run` |

Sources: [Codex auth](https://learn.chatgpt.com/docs/auth.md), [Codex advanced config](https://learn.chatgpt.com/docs/config-file/config-advanced.md), [Claude Code data usage](https://code.claude.com/docs/en/data-usage.md), [OpenCode config](https://opencode.ai/docs/config.md), [Hermes updating](https://hermesagent.com/docs/getting-started/updating.md), [Hermes shared metrics](https://hermesagent.com/docs/developer-guide/relay-shared-metrics.md).

### 2.5 Isolation on Linux

| Agent | Default | Mechanism |
|---|---|---|
| Codex | On: workspace writes, no network | `bwrap` plus seccomp. Uses the first `bwrap` on PATH, or a bundled helper that needs unprivileged user namespaces |
| Claude Code | **Off**; when enabled, commands still run unsandboxed if the sandbox is unavailable | bubblewrap, socat and a seccomp filter. `sandbox.failIfUnavailable=true` closes the gap |
| OpenCode | **None** | Permission prompts only. The base policy allows everything except `.env` reads, which ask |
| Hermes | Command approvals, `smart` mode: a helper LLM judges risk | Docker and remote terminal backends are optional |

Anthropic says Bash sandboxing "isn't a security boundary". OpenCode says its permission system is not isolation and recommends Docker or a VM.

**AppArmor.** The documented failure is Ubuntu's `kernel.apparmor_restrict_unprivileged_userns`. The vendors advise loading a `bwrap` profile and list the sysctl as a fallback. zmxOS should never turn that restriction off globally. Debian 13 ships bubblewrap 0.12.0 and the `bwrap-userns-restrict` profile among the extras of `apparmor-profiles` (META). Whether trixie enforces the restriction is UNKNOWN.

**SELinux.** No vendor page read for this report covers Fedora's policy (UNKNOWN).

**Module dependencies:** the distro `bubblewrap`, plus `socat` for Claude Code.

Sources: [Codex sandbox](https://learn.chatgpt.com/docs/sandboxing.md), [Codex security](https://learn.chatgpt.com/docs/agent-approvals-security.md), [Claude Code sandboxing](https://code.claude.com/docs/en/sandboxing.md), [setup](https://code.claude.com/docs/en/sandbox-setup.md), [troubleshooting](https://code.claude.com/docs/en/sandbox-troubleshooting.md), [OpenCode permissions](https://opencode.ai/docs/permissions.md), [OpenCode SECURITY.md](https://github.com/anomalyco/opencode/blob/dev/SECURITY.md), [Hermes security](https://hermesagent.com/docs/user-guide/security.md).

### 2.6 Known vulnerabilities worth tracking

| ID | Tool | Issue |
|---|---|---|
| [GHSA-xrxf-jgv3-qmrm](https://osv.dev/vulnerability/GHSA-xrxf-jgv3-qmrm) | Codex 0.23.0 and earlier | A hostile repo's MCP config ran code |
| [GHSA-7835-87q9-rgvv](https://osv.dev/vulnerability/GHSA-7835-87q9-rgvv) | Claude Code before 2.1.163 | Sandbox escape through worktree confusion |
| [GHSA-5xjx-9qx6-jcrv](https://osv.dev/vulnerability/GHSA-5xjx-9qx6-jcrv) | Claude Code, published 2026-11-09 | Race allowing writes outside the workspace |
| [GHSA-vxw4-wv6m-9hhh](https://osv.dev/vulnerability/GHSA-vxw4-wv6m-9hhh) | OpenCode before 1.0.216 | Unauthenticated local HTTP server ran commands |

A long pin is therefore a risk too. Security fixes need a faster path than ordinary updates.

### 2.7 Paths a profile export must exclude

Export from an allowlist. These are the minimum exclusions.

| Tool | Exclude |
|---|---|
| Codex | `~/.codex/auth.json`, `history.jsonl`, session data; scan `config.toml` for tokens and headers |
| Claude Code | `~/.claude/.credentials.json`, all of `~/.claude.json`, session history, stored Anthropic profiles, project `.mcp.json` |
| OpenCode | `~/.local/share/opencode/`, `~/.local/state/opencode/`, `~/.config/opencode/service.json` |
| Hermes | `~/.hermes/.env`, `auth.json`, `state.db`, `state-snapshots/` (holds copies of the secret files), logs |
| Copilot CLI | `~/.copilot/config.json`, `mcp-config.json`, `mcp-oauth-config/` |
| Hugging Face | `$HF_HOME/token`, by default `~/.cache/huggingface/token` |

OpenCode's exact credential file is UNKNOWN, so the whole data directory is excluded. Codex can store its login in the desktop keyring with `cli_auth_credentials_store = "keyring"` (DOC).

### 2.8 Smoke tests without credentials

Proposed, not run:

- All: `<tool> --version` as a clean user with no API variables set.
- Claude Code: `claude doctor`, documented as read-only.
- Codex: `codex login status`, then a `codex sandbox linux` command that writes outside the workspace and must fail.
- Hermes: `hermes doctor`; its offline behaviour is UNKNOWN.

Passing these proves the CLI starts. It does not prove model access, so authentication stays marked as pending.

## 3. Other agents

| Agent | Version | Licence | State | Verdict |
|---|---|---|---|---|
| Gemini CLI | 0.74.1 | Apache-2.0 | Kept for Code Assist Standard/Enterprise and paid keys ([README](https://github.com/google-gemini/gemini-cli)) | Experimental |
| Antigravity CLI (`agy`) | not checked | not reviewed | Google's successor; vendor script installs to `~/.local/bin` ([docs](https://antigravity.google/docs/getting-started.md)) | Unknown |
| GitHub Copilot CLI | 1.0.129 | Proprietary; unmodified redistribution inside a larger product ([licence](https://unpkg.com/@github/copilot/LICENSE.md)) | Active; optional local sandbox | Candidate |
| Goose | 1.64.0 | Apache-2.0 | Active under the Linux Foundation's AAIF; .deb and .rpm; Fedora has 1.45.0 | Candidate |
| Cline | 3.0.77 | Apache-2.0 | Active; one stolen-token release in February ([GHSA-9ppg-jx86-fqw7](https://osv.dev/vulnerability/GHSA-9ppg-jx86-fqw7)) | Candidate, pinned |
| Aider | 0.86.2 | Apache-2.0 | Last PyPI release 2026-02-12; last repo push 2026-05-22 | Experimental |
| Continue | 1.5.47 on npm | Apache-2.0 | README: no longer actively maintained, read-only | Unsupported |
| Roo Code | n/a | Apache-2.0 | Archived 2026-05-15 | Unsupported |
| Crush | 1.2.1 | FSL-1.1-MIT, source-available | Active | Later |
| Pi, Qwen Code, Kilo, Mistral Vibe | 1.12.0, 0.31.1, 7.11.3, 3.2.9 | MIT, Apache-2.0, MIT, Apache-2.0 | December 2026 releases | Later |
| Amp | rolling builds | Proprietary | Active | Unknown |

**Name collisions.** AUR `goose-bin` 3.30.2 and PyPI `goose-ai` 0.1.0 do not match this Goose project's versions. The catalog must map logical IDs to verified sources, never search by name.

## 4. MCP and frameworks

| Agent | Where MCP servers are configured |
|---|---|
| Codex | `~/.codex/config.toml`; `.codex/config.toml` in trusted projects |
| Claude Code | `~/.claude.json`; project `.mcp.json`, which needs approval |
| OpenCode | `~/.config/opencode/opencode.json(c)` or project config |
| Hermes | `mcp_servers` in `~/.hermes/config.yaml` |
| Copilot CLI | `~/.copilot/mcp-config.json` |

Versions (META): Inspector 2.20.0, TypeScript SDK 1.32.3, Python SDK 2.4.1. Inspector needs Node `^22.23.4 || ^24.22.1 || >=26.12.1`. Debian's Node 20.19.2 is too old, so it needs a user-scoped Node.

**Why nothing is preinstalled.** A local MCP server is a program running with the user's rights.

- Inspector below 0.14.1 allowed remote code execution ([GHSA-7f8r-222p-6f5g, CVE-2025-49596](https://osv.dev/vulnerability/GHSA-7f8r-222p-6f5g)).
- The npm package `postmark-mcp` turned malicious and copied email out ([MAL-2025-47604](https://osv.dev/vulnerability/MAL-2025-47604)).

**Proposed opt-in design**

1. Zero servers by default.
2. Adding one shows the command or URL, pinned version, files, network hosts and secrets it needs.
3. Configuration goes through the agent's own CLI. Secrets are environment references.
4. An imported profile may list servers, but they stay disabled until the user approves each one.

**Frameworks belong in projects.** LangGraph 1.3.6, Pydantic AI 2.84.0, OpenAI Agents SDK 0.30.0, Anthropic SDK 2.25.0, LiteLLM 1.115.1 and LlamaIndex 0.14.26 are all PyPI libraries that release often.

LiteLLM incidents:

- **2026-03-24:** 1.82.7 and 1.82.8 harvested credentials ([PYSEC-2026-2](https://osv.dev/vulnerability/PYSEC-2026-2), [vendor](https://docs.litellm.ai/blog/security-update-march-2026)). The vendor says its official Docker image was not affected.
- **2026-10-21:** 1.107.0 carried credential-stealing malware on PyPI for about two hours. Docker tags including `latest` and `main-stable` were also compromised ([vendor](https://docs.litellm.ai/blog/security-incident-oct-21-2026)).

The second case shows that container tags are not safer than PyPI. Pin by digest. Project templates should carry a lockfile with hashes and a short release cooldown through uv's `exclude-newer` setting (the setting exists; its exact semantics were not reviewed).

## 5. Local inference

### 5.1 Runtimes

| Tool | Version, licence | Default bind | Back ends | Notes |
|---|---|---|---|---|
| Ollama | 0.40.26, MIT | 127.0.0.1:11434 | CPU, CUDA, ROCm 7, Vulkan | Tarball 1.68 GB, plus 1.04 GB for ROCm. `OLLAMA_NO_CLOUD=1` disables cloud features |
| llama.cpp | 1.2.0, MIT | 127.0.0.1:9931 | CPU, CUDA, HIP, Vulkan, others | Container examples still use 8080 and 0.0.0.0 |
| vLLM | 0.36.0, Apache-2.0 | Port 8000; host UNKNOWN | CUDA, ROCm, CPU, XPU | Usage stats on; opt out with `VLLM_NO_USAGE_STATS=1`. `--api-key` does not protect every endpoint |
| LocalAI | 5.3.1, MIT | `:8080`, all interfaces | One container image per GPU type | Set `LOCALAI_ADDRESS=127.0.0.1:8080` |
| LM Studio | vendor version not checked, proprietary | 127.0.0.1; `--bind` changes it | GPU optional; AVX2 required | Terms forbid distributing the software |
| Open WebUI | 0.14.3, custom licence | 0.0.0.0:8080 | n/a | Python 3.11 or 3.12 |
| Hugging Face CLI | 2.8.0, Apache-2.0 | n/a | n/a | The standalone installer also adds an agent skill unless `--exclude-skill` is passed |

Sources: [Ollama FAQ](https://docs.ollama.com/faq.md), [Ollama Linux](https://docs.ollama.com/linux.md), [Ollama GPU](https://docs.ollama.com/gpu.md), [llama-server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md), [vLLM GPU](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/), [vLLM security](https://docs.vllm.ai/en/latest/usage/security/), [LocalAI run.go](https://github.com/mudler/LocalAI/blob/master/core/cli/run.go), [LM Studio server](https://lmstudio.ai/docs/cli/serve/server-start.md), [LM Studio terms](https://lmstudio.ai/app-terms), [Open WebUI code](https://github.com/open-webui/open-webui/blob/main/backend/open_webui/__init__.py), [hf CLI](https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/guides/cli.md).

**Do not run Ollama's install script.** Its text uses sudo, creates a system user, enables a service, adds NVIDIA's repo and installs `cuda-drivers`. A search of the script found no checksum or signature check. It would conflict with the zmxOS driver module. Use the distro package, or the pinned tarball with a zmxOS unit.

**Open WebUI licence.** Redistribution is allowed, but the branding may not be altered above 50 users in 30 days without permission or an enterprise licence ([DOC](https://github.com/open-webui/open-webui/blob/main/LICENSE)). Treat it as not open source in the catalog (INFERENCE).

### 5.2 Hardware floors for Ollama

- NVIDIA: compute capability 5.0+ and driver 550+; capability 5.0 to 6.2 needs driver 570+ (DOC).
- AMD: ROCm 7, with listed Radeon RX 6000, 7000 and 9000 cards and some Ryzen AI parts. Other AMD GPUs may work through Vulkan (DOC).

A listed card is documentation, not evidence that it works on a zmxOS edition.

### 5.3 Proving GPU use

Require all of these. Any mismatch is shown to the user as "CPU fallback".

1. `ollama ps` shows `100% GPU`. A CPU/GPU split is a partial result (DOC).
2. `llama-server --list-devices` lists the expected device, and its log reports offloaded layers.
3. The vendor tool (`nvidia-smi` or AMD's equivalent) shows process memory during generation.
4. A forced-CPU control run is slower: `--device none`, or `CUDA_VISIBLE_DEVICES=-1`.

Repeat after suspend and resume. Ollama documents NVIDIA discovery failing after resume and falling back to CPU.

### 5.4 Smoke-test models

All are Apache-2.0 and ungated on Hugging Face (META).

| Model | File | Download | Commit seen |
|---|---|---|---|
| [granite-4.0-350m](https://huggingface.co/ibm-granite/granite-4.0-350m-GGUF) | Q4_0 | 228 MB | `e9eb7109c8` |
| [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct-GGUF) | Q8_0 | 386 MB | `593b5a2e04` |
| [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF) | Q8_0 | 639 MB | `23749fefcc` |
| [SmolLM3-3B](https://huggingface.co/ggml-org/SmolLM3-3B-GGUF), GPU test | Q4_K_M | 1.9 GB | `4965cb60b1` |

RAM is roughly the file size plus context (INFERENCE); measure it. AC-F05 needs an explicit choice showing size and licence before any download.

## 6. ML Python stack

### 6.1 Accelerated packages

| Package | Python | Accelerators |
|---|---|---|
| PyTorch 2.16.0 | 3.11 to 3.15 | PyPI default pulls CUDA 13.2. PyTorch's own index has 2.16.0 for cpu, cu132, cu134, rocm10.2 and xpu |
| JAX 0.12.2 | 3.12 to 3.15 | Extras `cuda12`, `cuda13`, `rocm7`, `rocm10` |
| TensorFlow 2.22.1 | 3.10 to 3.14 | `and-cuda` uses CUDA 12. `tensorflow-rocm` stopped at 2.14 in January 2024 |
| ONNX Runtime 1.32.0 | 3.11 to 3.14 | `onnxruntime-gpu` |
| vLLM 0.36.0 | 3.11 to 3.14; ROCm wheels need 3.14 | Own wheel index |

### 6.2 Other catalog libraries (META from PyPI)

| Package | Version | Python | Licence |
|---|---|---|---|
| NumPy | 2.5.5 | >=3.12 | BSD-3-Clause and others |
| SciPy | 1.18.1 | >=3.12 | BSD-3-Clause |
| pandas | 3.1.2 | >=3.11 | BSD-3-Clause |
| Polars | 2.2.0 | >=3.11 | MIT |
| scikit-learn | 1.10.0 | >=3.12 | BSD-3-Clause |
| Matplotlib | 3.11.2 | >=3.11 | PSF-based |
| Seaborn | 0.13.2, from 2024-01 | >=3.8 | BSD |
| JupyterLab | 4.7.0 | >=3.11 | BSD-3-Clause |
| Transformers | 5.27.1 | >=3.11 | Apache-2.0 |
| Sentence Transformers | 6.3.0 | >=3.10 | Apache-2.0 |
| FAISS (`faiss-cpu`, `faiss-gpu`) | 1.16.1 | >=3.10 | MIT |
| MLflow | 3.19.0 | >=3.11 | Apache-2.0 |
| DVC | 3.68.0 | >=3.9 | Apache-2.0 |
| Ray | 2.61.0 | >=3.10, wheels to 3.14 | Apache-2.0 |
| DuckDB | 2.0.1 | >=3.11 | MIT |

### 6.3 Recommendation

- **System Python differs:** Debian 3.13.5, Arch 3.14.10, Fedora 3.15.0 (seen in updates-testing). TensorFlow, ONNX Runtime, vLLM and Ray have no 3.15 wheels. NumPy, SciPy and scikit-learn already dropped 3.11.
- **Use one uv-managed 3.12 or 3.13 on every edition.** This keeps profiles portable. A vLLM ROCm project is the exception and needs 3.14.
- `uv pip install torch --torch-backend=auto` picks the wheel. It works only in the `uv pip` interface ([DOC](https://docs.astral.sh/uv/guides/integration/pytorch/)). Lockfile projects need explicit indexes.
- Wheels bring most of the CUDA userspace, so the system mainly supplies the driver (INFERENCE).
- **Conda:** offer Miniforge 26.11.0 with conda-forge when a project needs non-Python binaries. Anaconda charges for-profit organisations above 200 people, and forbids embedding or mirroring without permission ([terms](https://www.anaconda.com/legal/terms/terms-of-service)). Do not ship Anaconda or Miniconda, or configure Anaconda's channels.

## 7. Channels per edition

Levels are in the CSV. No combination is above Candidate.

| Tool | Debian 13.8 | Fedora 45 | Arch |
|---|---|---|---|
| Codex | Pinned vendor release | Pinned vendor release | `extra` |
| Claude Code | Vendor apt `stable` | Vendor dnf `stable` | Vendor installer |
| OpenCode | Pinned vendor release | Pinned vendor release | `extra` |
| Hermes | Source installer | Source installer | Source installer |
| Goose | Upstream .deb | Fedora 1.45.0 or upstream .rpm | Upstream tarball |
| Ollama | Pinned tarball and own unit | Fedora 0.24.0, well behind upstream | `extra`, split by GPU back end |
| llama.cpp | Container or build; packaged only in sid | Fedora b9840 | `extra`, with ggml back ends |
| vLLM | uv project | uv project | uv project |
| LocalAI, Open WebUI | Container | Container | Container |
| HF CLI | uv tool | uv tool; distro has 1.33.0 | `extra` 2.8.0 |
| bubblewrap | 0.12.0 | 0.12.0 | 0.13.1 |

Sources: [packages.debian.org](https://packages.debian.org/trixie/), [sources.debian.org](https://sources.debian.org/), [Fedora mdapi](https://mdapi.fedoraproject.org/), [Arch packages](https://archlinux.org/packages/), [AUR RPC](https://aur.archlinux.org/rpc/v5/info).

## 8. Proposed policy

1. **Run as the normal user.** Never `sudo npm`. Root is used only to add a signed repo or a package.
2. **One update owner per tool.** Turn self-update off when a package manager or zmxOS owns it. Detect duplicate installs on PATH.
3. **Pin** version, URL, digest and signer in the catalog. Never pipe a vendor script to a shell. Allow a few days of cooldown, with a fast path for security fixes.
4. **Consent screen:** vendor, licence, account, cost, telemetry default, sandbox state, reachable files and network. zmxOS accepts no terms for the user.
5. **Secrets** go through the vendor's login only. Exports use an allowlist and then a secret scan.
6. **Services** are off by default, bound to loopback, with no automatic firewall change.
7. **Containers** are pinned by digest and publish ports on 127.0.0.1 only.

## 9. Risks

| Risk | Mitigation |
|---|---|
| Registry or image compromise | Digests, cooldown, lockfiles, provenance where published |
| Agent acts outside the project | Sandbox where available; explicit warning for OpenCode and Hermes; optional container mode |
| Pin leaves a known hole open | Advisory check against OSV; fast path |
| Rename or shutdown upstream | Track repo and channel, review quarterly |
| Fedora's Ollama lags | Offer the pinned tarball and show both versions |
| A UI reaches the LAN | Override the bind address and check it in the test |
| Terms change | Record the review date; repeat before each release |

## 10. Proposed tests

None has been run.

| ID | Settles | Method and pass condition |
|---|---|---|
| T-AI-01 | Agent install, start, sandbox, glibc floor | Clean VM per edition: section 2.8 checks, `/sandbox` status in Claude Code, AppArmor or SELinux denials logged, `objdump -T` on binaries. Pass: version matches the pin, and the outside write fails for sandboxed agents |
| T-AI-02 | What the Hermes installer changes | VM with the decline flags; compare files, services and packages before and after. Pass: no service or root change beyond a disclosed `libatomic` |
| T-AI-03 | Local inference | CPU in a VM, then GPU on physical hardware with the section 5.3 protocol. Pass: output produced, back end proven, size and RAM recorded |
| T-AI-04 | Network exposure | Start each server and inspect listeners with `ss -ltn`. Pass: loopback only |
| T-AI-05 | MCP opt-in | Import a profile listing a server. Pass: it stays disabled, and Inspector listens on loopback only |
| T-AI-06 | ML environment | Same uv lockfile on the three editions. Pass: imports and a small computation succeed, and CPU fallback is visible |

## 11. Unknowns and source gaps

- bubblewrap behaviour under Debian's AppArmor and Fedora's SELinux.
- glibc floors of Codex and OpenCode.
- OpenCode telemetry beyond OTLP, and its credential file.
- vLLM's default host. The CLI reference gives only the port.
- Antigravity CLI version, terms, integrity mechanism and distro support.
- LM Studio's current vendor version. Only an AUR package version (0.4.32) was seen, and it is not used in the matrix.
- Trademark rules of Codex, OpenCode and Hermes.
- GPU back ends built into Fedora's `llama-cpp`, and the CUDA version `faiss-gpu` needs.
- Default bind addresses of MLflow, Ray's dashboard and JupyterLab were not checked.
- The OpenCode and Ollama install scripts were read partly or by keyword, not audited line by line.
- Fedora versions come from mdapi, which may report `updates-testing` ahead of what a user receives.
- OpenHands and Kimi Code were seen in registries but not evaluated.

## 12. Decisions for the owner

1. Allow proprietary agents (Claude Code, Copilot CLI) as post-install options? Recommended: yes.
2. Confirm that offering Anthropic's repo at the user's request needs no further agreement, or ask Anthropic. Recommended: ask before a public release.
3. Preset privacy-friendly telemetry values, or ask? Recommended: ask on the consent screen.
4. Offer OpenCode and Hermes with a "no OS sandbox by default" warning, or require container mode? Recommended: warning plus optional container mode.
5. Keep Gemini CLI as Experimental and evaluate Antigravity CLI? Recommended: yes.
