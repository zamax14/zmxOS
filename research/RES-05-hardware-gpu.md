# RES-05: Hardware, drivers and GPU compute

| Field | Value |
|---|---|
| Research ID | RES-05 |
| Responsible | Research agent RES-05 |
| Scope | Hardware detection, NVIDIA/AMD/Intel graphics, CUDA, ROCm, Intel compute, OpenCL, Vulkan compute, laptops. AI agents are out of scope |
| Date | 2026-12-25 (access date of every URL here) |
| Status | Desk research complete. **Nothing was tested** |
| Requirements | R05, R06 (compute part); touches R11 and R12 |
| Acceptance criteria | Gate F: AC-F01, AC-F02, AC-F03, AC-F05, AC-F06 |
| Catalog | SOFTWARE_CATALOG.md section 7 and section 1 "Energía y hardware" |
| Bases evaluated | Debian 13.8 trixie, Fedora 45, Arch rolling at 2026-12-25; x86_64 |
| Main versions | NVIDIA 620.85.02, CUDA 13.5 Update 1, ROCm 10.2.0, Intel compute-runtime 26.44, Mesa 25.0.7 to 26.3.3 |
| Matrix | [compatibility/RES-05.csv](../compatibility/RES-05.csv) |

**Labels.** DOC: stated by a primary source. META: seen in package or repository metadata. INFERENCE: our reasoning. UNKNOWN: not established. A package listing does not show that the software works on given hardware.

## 1. Executive summary

1. **Debian is the hardest edition for NVIDIA.** Trixie and its backports offer only driver 550.163.01. Debian's tracker lists many open 2026 CVEs against it, and its open-module package stopped building at kernel 6.12.100. Recommendation: NVIDIA's own `debian13` APT repository, opt-in and pinned to a branch.
2. **Use open kernel modules for Turing and newer.** Maxwell, Pascal and Volta need the 580 legacy branch, which is packaged for Fedora (RPM Fusion) and Arch (AUR) but not for Debian 13.
3. **Do not build a GPU database.** Reuse NVIDIA's `supported-gpus.json` and add a small table from branch to package per edition.
4. **ROCm 10.2 lists gfx1103 officially, but only for Ryzen 100/200-series parts on Ubuntu.** The reference laptop's Phoenix1 APU is not listed.
5. **All consumer AMD compute in zmxOS is Experimental.** Debian 13 is official only for some Instinct cards; Fedora and Arch are absent from AMD's matrix.
6. **CUDA 13.5 is validated on Debian 13 and Fedora 44**, not on Fedora 45 or Arch.
7. **Prefer containers for compute.** The host supplies driver, firmware and device permissions. Host toolkits are opt-in.
8. **Debian 13 has no Intel compute runtime** (`intel-opencl-icd`).

## 2. Hardware detection

| Option | Evidence | Verdict |
|---|---|---|
| Kernel modalias, udev, hwdata | hwdata 0.394 in trixie, 0.412 in Fedora 45, 0.414 in Arch (META) | Base layer. Match on IDs; names are for display |
| `supported-gpus.json` | Shipped in `nvidia-driver-assistant` 0.68.70.10; 2332 entries with `devid`, `legacybranch` and feature flags; package copyright file is MIT (META) | **Source for mapping NVIDIA IDs to branches** |
| `nvidia-driver-assistant` | Prints the install command; accepts another `/sys`, os-release or JSON path ([DOC](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/driver-assistant.html)) | Reuse data and test options. Do not call `--install`: its output says use implies licence acceptance |
| Debian `nvidia-detect` | Wiki removed it as outdated and misleading ([DOC](https://wiki.debian.org/NvidiaGraphicsDrivers)); the 550 source still carries `.ids` lists (META) | Reject |
| `chwd` 1.25.0 | GPL-3.0-only, TOML profiles, installs through pacman ([META](https://github.com/CachyOS/chwd)) | Reference for PRIME and chassis-type rules |
| `ubuntu-drivers-common` | Published for Ubuntu (0.10.13); absent from Debian (META) | Reject |
| `isenkram` | 0.69 in trixie; absent from Fedora 45 (META) | Optional on Debian for non-GPU devices |
| `mhwd` | Not in Arch repos (META); its GitLab did not respond | UNKNOWN beyond that |

Entries in `supported-gpus.json` by branch (META): current 843, 580.xx 305, 470.xx 151, 390.xx 519, 340.xx 278, older 236. `0x28E1` (reference RTX 4050 Laptop) has no legacy branch and carries `kernelopen` and `gsp_proprietary_supported`.

**Proposed flow (INFERENCE).** Read PCI IDs; look up the branch; map branch and edition to a package; show licence, source and alternatives; install only after consent; verify after reboot. AMD and Intel graphics need no branch map because they follow kernel, Mesa and firmware.

## 3. NVIDIA

### 3.1 Branches

| Branch | GPUs | Lifecycle |
|---|---|---|
| R620 | Turing and newer | End of life September 2029 |
| R595 | Turing and newer | End of life March 2027 |
| R580 (latest seen 580.196.11) | Last branch for Maxwell, Pascal, Volta | End of life June 2028 |
| 470.256.02 | Kepler | Legacy |
| 390.157 | Fermi | NVIDIA support ended in 2022 |
| 340.108 | GeForce 8, 9, 200, 300 | NVIDIA support ended in 2019 |

Lifecycle: [NVIDIA data-center table](https://docs.nvidia.com/datacenter/tesla/drivers/supported-drivers-and-cuda-toolkit-versions.html) (DOC, updated 2026-11-04). Applying it to GeForce is INFERENCE. Legacy dates: [RPM Fusion](https://rpmfusion.org/Howto/NVIDIA) (DOC, edited 2026-12-02).

### 3.2 Open and proprietary modules: conflicting sources

- The [620.85.02 README](https://download.nvidia.com/XFree86/Linux-x86_64/620.85.02/README/kernel_open.html) describes a proprietary flavour for Turing, Ampere, Ada and Hopper, with Blackwell and later open-only. It recommends the open flavour.
- NVIDIA's [branch 620 packaging guide](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/recent-updates.html) says the proprietary modules "have been removed".
- The debian13 repository still lists `nvidia-kernel-dkms` 620.70.10 (META).

The contradiction may be a difference between the `.run` file and the packages (INFERENCE). Either way, open modules are the right default for Turing and newer.

### 3.3 Packages per edition

| | Debian 13 | Fedora 45 | Arch |
|---|---|---|---|
| Recommended | NVIDIA repo, `nvidia-open` 620.70.10 (DKMS) | RPM Fusion, `akmod-nvidia` 620.85.02 | `nvidia-open` or `nvidia-open-lts` 620.85.02, prebuilt; `nvidia-open-dkms` for other kernels |
| Distro's own | 550.163.01, not recommended | None | Same as above |
| 580 legacy | None: NVIDIA pins start at 590 | `akmod-nvidia-580xx` | AUR `nvidia-580xx-dkms` |
| 470 / 390 legacy | Only in sid | `akmod-nvidia-470xx`, `-390xx` | AUR |
| Alternative | `.run` installer (reject: bypasses APT) | negativo17, 620.85.02 | None needed |
| Hold a branch | `nvidia-driver-pinning-<branch>` | `dnf versionlock` | `linux-lts` with `nvidia-open-lts` |

All META. The NVIDIA repository base is `https://developer.download.nvidia.com/compute/cuda/repos/<distro>/x86_64/`.

- NVIDIA's guide lists [Debian 12 and 13](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/debian.html) and [Fedora 44](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/fedora.html) (DOC). The Debian wiki notes that NVIDIA's *desktop* drivers do not support Debian 13 from 595, while its data-center packages do.
- A `fedora45` repository exists, but contained only DCGM packages (META).
- RPM Fusion, negativo17 and NVIDIA driver packages must not be mixed.

### 3.4 Debian 550 in detail

- **Security:** the [Debian tracker](https://security-tracker.debian.org/tracker/source-package/nvidia-graphics-drivers) marks at least 30 CVEs from 2026 as "vulnerable (no DSA)" in trixie (DOC).
- **Build:** [bug 1143204](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1143204) (DOC, 2026-07-31) reports that the open-module package fails from 6.12.100, leaving the kernel package unconfigured. Fixes are in 550.163.01-4.1 and -7; trixie has -2 and backports -4 (META). Trixie-security now ships 6.12.122.
- **Proprietary flavour:** whether Debian's `nvidia-kernel-dkms` also fails is UNKNOWN.
- **Hardware:** no Debian-packaged driver supports Blackwell ([bug 1123801](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1123801)).

### 3.5 Secure Boot and MOK

| Edition | Flow | Source |
|---|---|---|
| Debian | DKMS signs with a local key; `mokutil --import`; confirm at reboot. 2048-bit key advised | [DOC](https://wiki.debian.org/SecureBoot) |
| Fedora | `kmodgenca -a`; `mokutil --import /etc/pki/akmods/certs/public_key.der`; reboot and confirm | [DOC](https://rpmfusion.org/Howto/Secure%20Boot) |
| Arch | The official ISO does not support Secure Boot; `sbctl` with user-managed keys | [DOC](https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot) |

- Confirmation needs a person at the console, so automation can queue enrolment but not finish it.
- Enrol before installing the driver: RPM Fusion warns that otherwise the driver is disabled and the screen goes blank.
- The signing key is on disk. RPM Fusion treats root encryption as mandatory to protect it.
- Never offer disabling Secure Boot as an automatic fix (R05).

### 3.6 Hybrid graphics

NVIDIA [discourages](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/optimus-laptops-and-multi-gpu-desktop-systems.html) `nvidia-prime`, envycontrol, bbswitch and Bumblebee, and points to `switcheroo-control` (DOC). It is packaged in all three bases (META) and is the single recommendation. GPU power state can be read from `/sys/bus/pci/devices/<id>/power/runtime_status`; note that `lspci` itself wakes the GPU.

### 3.7 Fallback

[NVK](https://docs.mesa3d.org/drivers/nvk.html) is conformant Vulkan 1.4 for Kepler to consumer Blackwell, and needs kernel 6.6 or newer. NVK with Zink is the default OpenGL for Turing and newer since Mesa 25.1 (DOC). Trixie's Mesa 25.0.7 predates that default, so Debian needs backports Mesa to get it. It suits the Live session, but gives no CUDA.

### 3.8 Containing kernel updates

1. Keep the previous kernel and its working module bootable.
2. Before making a new kernel the default, check that `modinfo -k <version> nvidia` succeeds and that the module is signed.
3. On Arch, offer `linux-lts` with `nvidia-open-lts` to NVIDIA users.
4. On Debian, keep NVIDIA machines on 6.12. NVIDIA validated CUDA 13.5 there, not on the 7.3 backport.

## 4. AMD and Intel graphics

| Component | trixie | backports | Fedora 45 stable | Arch |
|---|---|---|---|---|
| Kernel | 6.12.122 | 7.3.8 | 7.3.11 | 7.3.11; LTS 6.18.71 |
| Mesa | 25.0.7 | 26.1.6 | 26.3.2 | 26.3.3 |
| Firmware | 20250410 | 20261019 | 20261124 | 20261224 |

All META. Fedora stable values come from Bodhi (see section 13).

- GPUs launched after early 2025 are at risk on stock Debian 13 (INFERENCE from versions).
- Backports provides kernel, Mesa and firmware. Treat them as one "recent hardware" profile and upgrade them together.
- The riskiest Debian case is a machine that needs the backport kernel and also has NVIDIA. The reference laptop should not need it, as AD107 and Phoenix1 predate 6.12 (INFERENCE).
- Video acceleration: Debian has `mesa-va-drivers` and `intel-media-va-driver`; Arch has `intel-media-driver`; Fedora has `libva-intel-media-driver`. Fedora has no `mesa-va-drivers` package on mdapi, and its codec limits are UNKNOWN.

## 5. ROCm

Current release: 10.2.0, [matrix](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) dated 2026-08-28 (DOC). The debian13 repository metadata is dated 2026-11-12 (META).

| Family | Official Linux hosts (DOC) |
|---|---|
| Instinct MI350 (gfx950), MI300 (gfx942) | Ubuntu, RHEL, **Debian 13 with 6.12**, others |
| Instinct MI200, MI100 | Debian 13 not listed |
| Radeon RX 9000 / 7000, PRO | Ubuntu and RHEL |
| Ryzen APUs, including gfx1103 | Ubuntu 26.04.1 and 24.04.5, inbox kernel driver |

| Edition | Distro packages | AMD repository |
|---|---|---|
| Debian 13 | rocr 6.1.2, HIP 5.7.1, rocBLAS 5.5.1, no MIOpen: mismatched, reject | `https://stable.repo.amd.com/rocm/core/packages/debian13/`, `amdrocm10.2` |
| Fedora 45 | 7.2.x; the [HC SIG](https://fedoraproject.org/wiki/SIGs/HC) targets include gfx1103 | None for Fedora |
| Arch | 10.2, plus `python-pytorch-rocm` 2.16.0 | None for Arch |

**gfx1103 and the reference laptop.** AMD lists Hawk Point parts (for example Ryzen 7 250 and Ryzen 9 270). Phoenix1 `[1002:15bf]` is not listed. AMD's debian13 repository does ship gfx1103 builds of BLAS, DNN, FFT and SDK packages (META). The shared ISA suggests it will work (INFERENCE). It stays Experimental, and shared memory in a 14 GB machine will limit models.

**`HSA_OVERRIDE_GFX_VERSION`.** It did not appear in our search of AMD's environment-variable reference, and only community sources recommended it. Never set it by default. Native gfx1103 builds should make it unnecessary (INFERENCE).

**Permissions.** AMD documents `render` and `video` membership, or a udev rule with mode `0666` ([DOC](https://rocm.docs.amd.com/en/latest/install/rocm.html)). Use group membership; `0666` opens the device to every local user.

**Containers.** AMD documents passing `/dev/kfd` and the DRI devices with `--device`, without a toolkit, or using its container toolkit ([DOC](https://rocm.docs.amd.com/en/latest/install/docker-containers.html)). This gives one userspace for all editions but does not make the host officially supported.

## 6. CUDA

- **Toolkit:** 13.5 Update 1. Since 13.4 it does not install a driver ([DOC](https://docs.nvidia.com/cuda/cuda-installation-guide-linux/)).
- **Drivers:** 13.x needs 580 or newer for minor-version compatibility; 13.5 is matched to R620; 12.x needs 525 or newer ([DOC](https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html)).

| Edition | Route | Status |
|---|---|---|
| Debian 13 | NVIDIA repo: `cuda-toolkit` 13.5.1, `cudnn9-cuda-13` 9.29 | Validated by NVIDIA on 13.7, kernel 6.12.111 (DOC) |
| Fedora 45 | NVIDIA `fedora44` repo with driver packages excluded ([RPM Fusion](https://rpmfusion.org/Howto/CUDA)), or negativo17 | Only Fedora 44 validated |
| Arch | `cuda` 13.5.1 and `cudnn` 9.29 in `extra` | Not in NVIDIA's matrix |

- **Compiler:** CUDA 13.5 accepts GCC 6 to 16 (DOC). Fedora 45 targets GCC 16.2, which should fit (INFERENCE).
- **Older GPUs:** RPM Fusion states CUDA up to 12.x for the 580 branch.
- **TensorRT:** 11.5.0.63 on PyPI and AUR, proprietary (META). OS and GPU matrix UNKNOWN.
- **NVIDIA Container Toolkit:** 1.20.3 in Arch `extra` and NVIDIA's APT repos. Not in Debian, and not found in Fedora. Since 1.18, `nvidia-cdi-refresh` generates the CDI file; some events still need manual regeneration ([DOC](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html)).

## 7. Intel, OpenCL and Vulkan compute

| Component | Debian 13 | Fedora 45 | Arch |
|---|---|---|---|
| compute-runtime | Absent (forky has 26.27) | 26.44 | 26.44 |
| Level Zero loader | 1.20.6 | 1.34.0 | 1.34.0 |
| oneAPI toolkit | Intel APT repo, 2026.3.0 | Intel RPM repo reachable; support UNKNOWN | 2026.0.1; DPC++ 2026.3.0 |
| oneDNN | 3.7.2 | 3.14.2 | 3.11.3 |
| rusticl | `mesa-opencl-icd` | `mesa-libOpenCL` | `opencl-mesa` |
| PoCL (CPU) | 6.0 | 7.1 | 7.2 |

All META.

- [compute-runtime](https://github.com/intel/compute-runtime) covers Tiger Lake and newer plus Arc. Gen8 to Gen11 need separate `legacy1` packages (DOC).
- Official oneAPI 2026 support for Debian 13 and Fedora 45 is UNKNOWN: Intel's requirements page could not be read.
- [rusticl](https://docs.mesa3d.org/rusticl.html) exposes no device unless `RUSTICL_ENABLE` is set or the distro opts in (DOC). Distro defaults were not checked.
- Vulkan is the most portable compute baseline: Mesa or NVIDIA provides it on every edition.

## 8. Compute checks (NOT RUN)

A check passes only if it names a non-CPU device, computes a verified result and exits non-zero otherwise. Seeing a device is not enough: PoCL and llvmpipe both present CPU devices.

```bash
# CUDA or ROCm through PyTorch (ROCm also uses the "cuda" API)       NOT RUN
python3 -c "import torch as t; assert t.cuda.is_available(),'CPU FALLBACK'; d=t.device('cuda'); a=t.randn(1024,1024); r=(a.to(d)@a.to(d)).cpu(); assert t.allclose(r,a@a,atol=1e-2); print(t.cuda.get_device_name(0),t.version.cuda,t.version.hip)"
# CUDA container through CDI (device pre-check)                       NOT RUN
podman run --rm --device nvidia.com/gpu=all <cuda-image> nvidia-smi -L
# ROCm: GPU agent with the expected ISA (pre-check)                   NOT RUN
rocminfo | grep -E 'Device Type: +GPU|gfx1103'
# SYCL with CPU devices hidden (pre-check)                            NOT RUN
ONEAPI_DEVICE_SELECTOR=level_zero:gpu sycl-ls
# OpenCL: at least one GPU device (pre-check)                         NOT RUN
clinfo --raw | grep CL_DEVICE_TYPE_GPU
# Vulkan: a non-CPU device (pre-check)                                NOT RUN
vulkaninfo --summary | grep -E 'deviceType.*(DISCRETE|INTEGRATED)_GPU'
```

Only the first command computes. AC-F03 still needs a small vector-add program for HIP, SYCL, OpenCL and Vulkan that requests a GPU explicitly.

## 9. Laptops

| Topic | Finding | Recommendation |
|---|---|---|
| Power daemons | Fedora moved to `tuned-ppd` ([DOC](https://fedoraproject.org/wiki/Changes/TunedAsTheDefaultPowerProfileManagementDaemon)). TLP [conflicts](https://linrunner.de/tlp/faq/ppd.html) with power-profiles-daemon (DOC). Arch `tlp` conflicts with `tuned`; `tlp-pd` with power-profiles-daemon and tuned-ppd (META) | One provider: `tuned-ppd` on Fedora, `power-profiles-daemon` on Debian and Arch. TLP opt-in as a swap |
| auto-cpufreq | Forky and AUR only (META) | Do not offer on Debian or Fedora |
| Suspend | NVIDIA documents extra steps to preserve video memory; S0ix is off by default ([DOC](https://download.nvidia.com/XFree86/Linux-x86_64/620.85.02/README/powermanagement.html)) | Test per machine |
| Hibernation | Lockdown disallows unencrypted hibernation ([DOC](https://man7.org/linux/man-pages/man7/kernel_lockdown.7.html)) | Do not promise it with Secure Boot |
| fwupd | 2.0.20, 2.1.10, 2.1.10. Reports include IP and a hashed machine ID ([DOC](https://lvfs.readthedocs.io/en/latest/privacy.html)) | Never auto-flash; ask before sending reports |
| Docks | `bolt` in all bases (META). DisplayLink not investigated | UNKNOWN per dock |
| MIPI webcams | Mainline has the [IPU6 receiver](https://docs.kernel.org/admin-guide/media/ipu6-isys.html) (DOC). RPM Fusion ships `akmod-intel-ipu6` (META) | Experimental. The reference laptop is AMD, so it cannot test this |
| Wi-Fi and Bluetooth firmware | Debian: vendor packages in `non-free-firmware`. Fedora: subpackages. Arch: split `linux-firmware` (META) | Ship the full set on the ISO |

## 10. Licence, redistribution and trust

| Item | Finding |
|---|---|
| NVIDIA driver | The [licence](https://www.nvidia.com/en-us/drivers/nvidia-license/linux/) allows distribution for systems with OSI-licensed kernels if binaries are unmodified and the agreement is included (DOC). Bundling looks possible; get legal review |
| CUDA Toolkit | The [EULA](https://docs.nvidia.com/cuda/eula/index.html) forbids distributing the SDK as a stand-alone product (DOC). Download on the user's machine; do not bundle |
| cuDNN, TensorRT, Nsight | Proprietary (META); terms not read. Do not bundle |
| Open kernel modules | MIT and GPL-2.0-only |
| NVIDIA Container Toolkit | Apache-2.0 |
| ROCm components | Mostly MIT or NCSA in Arch metadata |
| Intel compute-runtime | MIT; the oneAPI toolkit is under an Intel EULA |
| Third-party repositories | NVIDIA, AMD, Intel and RPM Fusion need per-repo keys and limited pinning |
| AUR legacy drivers | User-maintained; show source, require opt-in |

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Kernel update breaks the NVIDIA module | Section 3.8, plus a nouveau boot entry |
| Vendor repo replaces distro packages | APT pinning or `excludepkgs`, limited to named packages |
| CPU fallback goes unnoticed | Section 8 rules |
| Pascal or older on Debian | Use nouveau and state that CUDA is unsupported |
| Fedora 45 is ahead of CUDA validation | Containers first; label Experimental |
| "gfx1103 supported" read as covering Phoenix1 | Match PCI ID and CPU model, not only the ISA |
| 580 branch ends June 2028 | Record end of life in the catalog |

## 12. Unknowns and proposed tests

Physical tests use the reference hybrid laptop from a dedicated external SSD, never its internal disk, with permission asked for each test. No officially supported ROCm GPU is available, so official ROCm support cannot be tested.

| Test ID | Settles | Where |
|---|---|---|
| T-GPU-NV-01 | NVIDIA 620 on each edition: install, MOK, reboot, kernel update, repeat | VM for build and signing; laptop for the GPU |
| T-GPU-NV-02 | Whether Debian's 550 builds on 6.12.122, both flavours | VM |
| T-GPU-NV-LEGACY | 580 packages build on current kernels | VM; no legacy GPU available |
| T-GPU-NVK | nouveau and NVK in a Live session | Laptop |
| T-GPU-PRIME | Offload, and dGPU suspended when idle | Laptop |
| T-GPU-CUDA | CUDA compute; `fedora44` repo on Fedora 45 | VM to compile; laptop to run |
| T-GPU-CDI | GPU container, rootless | Laptop |
| T-GPU-TRT | TensorRT import and one inference | Laptop |
| T-GPU-ROCM | Phoenix1 on ROCm without an override, host and container | Laptop |
| T-GPU-INTEL | Level Zero and SYCL | No Intel GPU available |
| T-GPU-OCL, T-GPU-VK | GPU selected, CPU rejected | Laptop |
| T-HW-BOOT, T-HW-GFX, T-HW-VAAPI | Boot, acceleration, video decode | Laptop |
| T-HW-SB, T-HW-KMOD | Signing and rebuild after a kernel update | VM with Secure Boot firmware |
| T-HW-WIFI, T-HW-AUDIO, T-HW-FW | Firmware present and devices working | Laptop |
| T-HW-SUSPEND, T-HW-POWER | 20 suspend cycles; profile switching | Laptop |
| T-HW-DOCK, T-HW-CAM | Dock and webcam | Needs suitable hardware |
| T-HW-FWUPD | List devices only; no flashing | Laptop |

A VM cannot certify GPU, suspend, dock or webcam behaviour (AC-F01).

## 13. Source gaps and corrections

- **Fedora versions.** The mdapi endpoint returned builds older than Bodhi stable (kernel 7.2.11 against 7.3.11). The main hardware rows use [Bodhi](https://bodhi.fedoraproject.org/updates/?releases=F45&status=stable). Other Fedora versions come from mdapi and may be behind.
- **Corrected since the first report:** Fedora 45 kernel, Mesa, firmware, fwupd, tuned and Intel runtime versions; the claim that all editions already get NVK+Zink by default (Debian needs backports); and Arch kernel and firmware, which moved during the day.
- **Not readable:** NVIDIA's TensorRT support matrix, Intel's oneAPI 2026 system requirements, Manjaro's `mhwd` repository.
- **Not checked:** DisplayLink, Fedora LTS kernels, Nsight and cuDNN RPMs, cuDNN licence text, IPU7, distro defaults for rusticl.
- **Weaker evidence:** the Debian wiki driver tables carry stamps from December 2025 to February 2026.

## 14. Decisions for the owner

1. Accept NVIDIA's APT repository as the opt-in Debian route? Recommended: yes, pinned.
2. Put the NVIDIA driver on the ISO, or download it after consent? Recommended: download, with nouveau/NVK in the Live session.
3. Declare Maxwell, Pascal and Volta unsupported for the proprietary driver on Debian? Recommended: yes.
4. Allow AUR packages for legacy GPUs on Arch?
5. Include Secure Boot in the Arch edition's MVP?
6. Accept that ROCm ships as Experimental until supported hardware is available? Recommended: yes.
