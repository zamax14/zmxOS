# Catálogo inicial de software y capacidades

Este documento es el inventario inicial de candidatos que zmxOS debe evaluar y ofrecer cuando sea viable. **No afirma que todos estén disponibles, sean redistribuibles o funcionen en las tres ediciones.** Nombres de producto no equivalen a nombres de paquetes. La investigación debe resolver canal, versión, hardware, dependencias, licencias y pruebas; herramientas que no sean viables deben quedar como no soportadas con explicación, no desaparecer del inventario.

No instalar todo. Los módulos opcionales son seleccionables individualmente; el instalador y el gestor posterior consultarán un catálogo estructurado versionado. **Toda herramienta es opcional:** aparece tanto durante la instalación como en el catálogo interno del sistema ya instalado, y nada opcional viene preseleccionado. Los presets solo marcan casillas cuando el usuario los elige, y son editables. Las alternativas no se deben instalar a la vez si entran en conflicto.

## 1. Sistema base y operación

| Grupo | Candidatos/capacidades |
|---|---|
| Base upstream | Kernel, bootloader, init/service manager, utilidades POSIX, coreutils, util-linux, system logging, CA certificates, locales, timezone, network/time synchronization; componentes apropiados según edición. |
| Gestores | APT/dpkg (Debian), DNF/RPM (Fedora), Pacman (Arch); Flatpak y Flathub opcionales. Evaluar Nix, AppImage, Homebrew/Linuxbrew, Snap, AUR, Copr, repos terceros y proveedores solo si justifican valor, licencia y seguridad. No mezclar gestores nativos en la raíz. |
| Terminal utilities | curl, wget, rsync, tar, gzip, zip/unzip, xz, zstd, 7-Zip, file, tree, jq, yq, ripgrep, fd, fzf, bat, eza, less, tldr, man, GNU findutils, GNU parallel, entr, watch, xdg-utils. |
| Sistema/observación | htop, btop, fastfetch, ncdu, dust, lsof, strace, sysstat, lm-sensors, nvme-cli, smartmontools, pciutils, usbutils, dmidecode, inxi, stress-ng, fio; herramientas con privilegios según necesidad. Rendimiento de código: hyperfine, perf, bpftrace, heaptrack, samply, rr. |
| Compilación base | GCC, Clang/LLVM, make, CMake, Ninja, pkg-config/pkgconf, binutils, libc headers, Git, GDB, LLDB, Valgrind, Meson, patchelf, ccache, autoconf, automake, libtool. |
| Archivos/backup | Herramientas ext4/Btrfs/XFS según FS soportado, LUKS/cryptsetup, LVM, GParted, Disks, Snapper, Timeshift, BorgBackup, Restic, Déjà Dup, rclone, SMB/CIFS, NFS, SSHFS, Syncthing. No exigir varios motores de backup/snapshots. |
| Seguridad/credenciales | Firewall upstream (nftables, firewalld, UFW según base), OpenSSH client/server opcional, keyrings de desktop, GnuPG, age, pass, KeePassXC, Bitwarden/1Password como opciones, SELinux/AppArmor según upstream, auditabilidad, usbguard opcional. No modificar seguridad por defecto para acomodar software. |
| Energía y hardware | power-profiles-daemon u opción compatible, TLP/auto-cpufreq como alternativas no simultáneas si conflictivas, fwupd, tuned, upower, acpi; microcode Intel/AMD, firmware, drivers, Mesa, Vulkan, libva, ALSA/PipeWire/WirePlumber y alternativas nativas. |

## 2. Entorno de escritorio y sesiones gráficas

| Tipo | Candidatos |
|---|---|
| Escritorios completos | KDE Plasma, GNOME, COSMIC, Xfce; evaluar Cinnamon, MATE, LXQt si añaden valor y capacidad de soporte. |
| Compositores tiling | Hyprland, Sway; evaluar niri, River u otros con evidencia. Distinguir Wayland, X11 y XWayland. |
| Login/sesión | SDDM, GDM, LightDM, greetd y opciones nativas; elegir por compatibilidad, no instalar gestores redundantes. |
| Shell de escritorio modular | Waybar, HyprPanel, AGS/Astal o Quickshell (evaluar, no asumir); Rofi con soporte adecuado, Wofi, Fuzzel, Walker; notificaciones Mako, SwayNC, Dunst según protocolo. |
| Lock/idle/monitor | hyprlock, hypridle, swaylock, swayidle, wlogout, Kanshi, wlr-randr, herramientas nativas del compositor y DE. |
| Fondo/capturas | Hyprpaper, swww, swaybg, herramientas nativas, grim, slurp, Flameshot, Spectacle, screenshot de GNOME, OBS. |
| Clipboard/portals | wl-clipboard, cliphist, xdg-desktop-portal y backends por desktop, polkit agent, secret service/keyring, XWayland, screen share. |
| Exploración de archivos | Dolphin, Nautilus/Files, Thunar, PCManFM-Qt, Nemo, Yazi, Ranger, lf, Midnight Commander. |
| Preferencias visuales | Temas, cursores, iconos, fuentes (Inter, JetBrains Mono, Fira Code, Cascadia Code, Nerd Fonts, Noto según licencias), wallpaper propio, paneles, atajos, escala, gestures, estilo clásico/minimalista/tiling/terminal-centric. Evitar copiar assets propietarios. |
| Accesibilidad | Atajos, navegación teclado, alto contraste, escala, lector de pantalla Orca cuando compatible, on-screen keyboard, input methods (IBus/Fcitx5), localización. |

Cada sesión declarará conjunto mínimo funcional, aplicaciones predeterminadas, soporte multi-monitor, captura/compartir pantalla, energía, audio, lock, red, clipboard y fallback. Hyprland/Sway son compositores; requieren composición deliberada de estos elementos. Investigar combinaciones con drivers y versiones; no garantizarlas por nombre.

## 3. Terminal, shell, dotfiles y workflow

| Grupo | Candidatos |
|---|---|
| Terminal gráfica | Ghostty, Kitty, Alacritty, WezTerm, Foot (Wayland), Konsole, GNOME Terminal, Tilix. |
| Shell | Bash, Zsh, Fish, Nushell. |
| Prompt/plugins | Starship, Oh My Zsh, Zinit, Antidote, Fisher, zoxide, atuin (sin sync por defecto). |
| Multiplexor | tmux, Zellij, GNU Screen. |
| Dotfiles y entorno | chezmoi, GNU Stow, yadm, direnv, mise, asdf. Importar solo config autorizada, cambios revisables; no copiar secretos o chocar PATH. |
| Productividad CLI/TUI | fzf, ripgrep, jq, yq, lazygit, lazydocker, GitHub CLI (gh), glab, tig, just, Task, watchexec, HTTPie, curlie, Jujutsu (jj), delta, difftastic. GitUI, Glow, asciinema. |

## 4. Lenguajes, SDK, runtimes y gestores

| Ecosistema | Candidatos |
|---|---|
| Python | Python 3 (versiones soportadas por edición/proyecto), uv, pip/pipx, venv, pyenv, Conda (Miniconda/Miniforge según términos y fuente), Mamba/micromamba, Poetry, Hatch, PDM; JupyterLab/notebook, pytest, Ruff, Black, mypy. No instalar globalmente en Python de sistema ni aceptar términos sin decisión. |
| JavaScript / TypeScript | Node.js, Bun, Deno; npm, pnpm, Yarn; fnm, nvm, Volta, mise; TypeScript, ESLint, Prettier, Vitest; Vite/CLI según proyecto. |
| Rust | rustup, Cargo, rustfmt, Clippy, rust-analyzer, toolchains stable/nightly seleccionables, cargo-nextest, cargo-watch. |
| Go | SDK oficial, módulos Go, gopls, Delve, golangci-lint. |
| C / C++ | GCC, Clang/LLVM, CMake, Ninja, Meson, GDB, LLDB, clangd, clang-format, Conan, vcpkg, Valgrind, sanitizers, cross-compilers. |
| Java / JVM | OpenJDK/Temurin u otros distribuidores licenciados, Maven, Gradle, SDKMAN!, Kotlin, Scala, sbt, Groovy; seleccionar JDK compatible. |
| .NET | SDK .NET, runtime, dotnet CLI, NuGet, F#, C#, Mono si requerido, netcoredbg; validar arquitectura y repos. |
| PHP | PHP CLI, Composer, Laravel installer, extensiones opcionales, phpunit, Symfony CLI. |
| Ruby | Ruby, RubyGems, Bundler, rbenv, ruby-build; Rails por elección. |
| Elixir / Erlang | Elixir, Erlang/OTP, Mix, Hex, version manager apropiado. |
| Otros | Lua/LuaRocks, Zig, Swift Linux, Dart/Flutter, R/CRAN, Julia/juliaup, Perl, Haskell/GHC/Cabal/Stack, OCaml/opam, Nim, Clojure CLI/Leiningen, Lisp/SBCL. |
| Mobile | Android SDK/CLI, Android Studio, adb/fastboot, Android emulator, JDK compatible, Flutter, React Native CLI, KVM. iOS build nativo no se promete en Linux. |
| Embedded y hardware | PlatformIO, Arduino CLI/IDE, ESP-IDF, OpenOCD, avrdude, arm-none-eabi, picotool, gdb-multiarch, serial console, KiCad, udev rules específicas con permisos acotados. |
| WebAssembly | wasm-pack, Emscripten, Wasmtime, WABT, wasm-tools. |
| Reproducibilidad | mise/asdf, toolchain lock por proyecto, devcontainers, language envs; no acoplar todas las versiones al host. |

Los compiladores e intérpretes requieren prueba de versión y ejecución mínima. No forzar coexistencia de todos los SDK managers; elegir y configurar el que el usuario prefiera, con dependencias y riesgo visible.

## 5. Editores, IDE, diseño y colaboración de código

| Grupo | Candidatos |
|---|---|
| Editores | VS Code, VSCodium, Zed, Neovim, Vim, Emacs, Helix, Kate, Micro, Geany, Sublime Text. |
| IDE | JetBrains Toolbox/IDEs (IntelliJ IDEA, PyCharm, WebStorm, CLion, GoLand, Rider, DataGrip; revisar licencia), Android Studio, Eclipse, Qt Creator, GNOME Builder, Code::Blocks, RStudio/Posit. |
| SCM y review | Git, Git LFS, GitHub CLI, GitLab CLI, lazygit, Meld, KDiff3, P4 client si soportado; firma SSH/GPG opcional sin exportar claves. Lefthook como alternativa a pre-commit. |
| APIs | Bruno, Postman, Insomnia, HTTPie, curl, gRPCurl, Protobuf tools, OpenAPI tooling, websocat. mitmproxy, k6, oha, WireMock. |
| Testing/security dev | pre-commit, commitlint, Semgrep, Gitleaks, Trivy, Grype, Syft, pip-audit, OSV-Scanner, linters específicos, Playwright browsers/CLI y Cypress según elección. No ejecutar scanners ofensivos automáticamente. ShellCheck, shfmt, actionlint, Hadolint, yamllint, typos, TruffleHog, Betterleaks. |
| Docs/diagramas | Pandoc, Graphviz, Mermaid CLI, PlantUML, MkDocs, Sphinx, Doxygen, TeX Live opcional, Markdown editors. Zeal. |
| Secretos de proyecto | SOPS con age, fnox, dotenvx; en equipo: OpenBao, Infisical, Doppler, Vault (solo clientes, sin servidor por defecto); gopass y rbw como clientes de contraseñas. Las claves privadas nunca se exportan. |
| Identidad y llaves | Agente SSH por escritorio, llaves FIDO2/YubiKey (libfido2, yubikey-manager), firma de commits con SSH, identidades Git por carpeta. |
| Funciones propias | `zmxos doctor` (diagnostica sin modificar) y asistente de identidad, ambos a petición del usuario. Después: preparación de proyectos y protección de secretos por repositorio. |
| Evaluados y no ofrecidos | devenv, Devbox y pixi: se solapan con mise y uv. Se respetan si ya están instalados. |

## 6. Herramientas AI, agentes y modelos locales

| Grupo | Candidatos |
|---|---|
| Agentes de código explícitos | OpenAI Codex (CLI), Anthropic Claude Code, OpenCode, Hermes Agent (confirmar proyecto exacto, proveedor, canal oficial y compatibilidad; no confundir con modelos homónimos). |
| Otros agentes a evaluar | Gemini CLI, GitHub Copilot CLI, Aider, Continue, Goose, Cline/Roo Code y herramientas oficiales o comunitarias según evidencia. |
| MCP y frameworks | MCP inspector/SDK, herramientas de desarrollo de servidores MCP y runtimes; LangGraph, Pydantic AI, OpenAI Agents SDK, Anthropic SDK, LiteLLM, LlamaIndex como dependencias por entorno/proyecto, no paquetes de sistema universales. |
| Inferencia local | Ollama, llama.cpp, vLLM, LocalAI, LM Studio (si forma de distribución compatible/licenciada), Hugging Face CLI/Hub, Open WebUI opcional (servicio local y credenciales explícitas). |
| Datos/ML | NumPy, SciPy, pandas, Polars, scikit-learn, Matplotlib/Seaborn, JupyterLab, PyTorch, TensorFlow, JAX, ONNX Runtime, Transformers, Sentence Transformers, FAISS, MLflow, DVC, Ray, DuckDB; preferir envs aislados e investigar compatibilidad CPU/GPU. |
| Modelos | Catálogo opcional de runtimes/modelos con licencias, memoria, disco, descarga y hardware verificados; sin incluir pesos por defecto. |
| Seguridad IA | Configuración por usuario, sandbox/alcance selectivo, login y API keys por flujo oficial, costes y términos visibles; no copiar secretos, no habilitar permisos root, no iniciar MCP/servicios externos automáticamente. |

Instalación del binario no equivale a acceso a un modelo o cuenta. Si no hay credenciales, validar solo arranque/CLI local y registrar autenticación pendiente.

## 7. Hardware, drivers y GPU Computing

| Familia | Candidatos/capacidades |
|---|---|
| Driver y firmware | Paquetes upstream de kernel, linux-firmware o equivalentes, microcode Intel/AMD, firmware de Wi-Fi/Bluetooth, Mesa, Vulkan ICD, libva, VA-API, drivers gráficos Intel/AMD, audio, USB, power management. |
| NVIDIA | Driver compatible por generación (rama oficial, módulos abiertos cuando aplicable, alternativas libres según pruebas), Secure Boot/módulos externos, PRIME/hybrid, nvidia-smi, CUDA Toolkit, cuDNN, TensorRT, NVIDIA Container Toolkit, herramientas de profiling cuando sean compatibles. |
| AMD | AMDGPU/Mesa y firmware según base; **ROCm** explícito, HIP, rocBLAS, MIOpen, amdsmi/rocm-smi según release, profiling y herramientas de desarrollo. Verificar GPU ID, matriz oficial, soporte kernels y componentes por versión; permitir experimental con advertencias, nunca declarar soporte universal. |
| Intel | Graphics driver upstream, Mesa, oneAPI, oneDNN, Level Zero, SYCL, Intel GPU tools, toolkit de cómputo compatible. |
| Alternativas | OpenCL ICD por hardware, Vulkan compute, SPIR-V; llvmpipe/software rendering solo como fallback explícito. |
| Diagnóstico | lspci, lsusb, lshw/hwinfo/inxi, udev, glxinfo/vulkaninfo, vainfo, modinfo, journalctl, sensors, nvidia-smi, herramientas AMD/Intel; no exponer identificadores privados. |

Detectar el hardware primero; luego recomendar, permitir opt-in propietario, resolver versión de driver y toolkit conjunta y comprobar ejecución GPU real. Gaming no depende de estas toolchains de desarrollo.

## 8. Gaming

| Grupo | Candidatos |
|---|---|
| Steam | Steam nativo/Flatpak según soporte; **Proton oficial**, instalación/gestión desde canal legítimo, configuración de Steam Play y versiones seleccionables. |
| Compatibilidad | Proton-GE, ProtonUp-Qt, ProtonPlus, Wine, Winetricks, Bottles. Verificar que son variantes y mecanismos distintos; no copias de juegos ni bypass de DRM/anti-cheat. |
| Otros launchers | Lutris, Heroic Games Launcher (Epic/GOG/Amazon según soporte), itch app si disponible. |
| Rendimiento | GameMode, MangoHud, Gamescope, goverlay, diagnóstico Vulkan y multilib/32-bit donde corresponda. |
| Periféricos | Gamepad/HID, Bluetooth, audio, controles, Steam Input según soporte. |
| Grabación/stream | OBS Studio, Sunshine/Moonlight compatibles según hardware y voluntad del usuario, captura de pantalla. |

No instalar juegos, ni iniciar sesión ni garantizar anti-cheat. Validar Steam se inicia, Vulkan operativo, Proton disponible desde Steam, y prueba pública legítima si autorizada; si no existe cuenta/entorno físico, consignar evidencia y límites.

## 9. Contenedores, cloud e infraestructura

| Grupo | Candidatos |
|---|---|
| Containers | Docker Engine/CLI, Compose, Buildx, Podman, Podman Compose, Buildah, Skopeo, containerd/nerdctl, Distrobox, Toolbox, Dev Containers, dive, lazydocker. Evaluar rootless, sockets, ownership y conflictos. |
| Kubernetes | kubectl, Helm, Kustomize, kind, minikube, k3d, k9s, kubectx/kubens, stern; clusters únicamente bajo selección, no servicios automáticos. |
| IaC/config | Terraform, OpenTofu, Terragrunt, Pulumi, Ansible, Packer, Vagrant, policy tools (OPA/Conftest). Revisar licencias y alternativas por edición. TFLint, Checkov, Infracost, Tilt, Argo CD CLI, Flux CLI, Dagger. |
| Cloud CLIs | AWS CLI v2, Azure CLI, Google Cloud CLI, Cloudflare Wrangler/cloudflared, gh, doctl, flyctl, Render/Railway/Vercel CLI según valor y fuentes. No solicitar cuentas ni iniciar túneles. Credenciales: aws-vault, Granted. |
| Virtualización | KVM, QEMU, libvirt/virsh, Virt-Manager, GNOME Boxes, virt-viewer, OVF tooling; VirtualBox opcional con atención a módulos/licencia. |
| Red y acceso | OpenSSH, WireGuard, OpenVPN, Tailscale, NetBird, remmina/FreeRDP, mosh, iproute2, iputils, bind tools/dig, tcpdump/Wireshark, traceroute, netcat, iperf3, nmcli, nmap solo uso autorizado; no activar VPN/servidores o red avanzada sin acción del usuario. HTTPS local: mkcert, step-cli, Caddy; instalar la herramienta no implica confiar en su autoridad local. |
| CI/local | act, GitLab Runner opcional, GitHub Actions local tooling, pre-commit. No registrar runners a cuentas automáticamente. |
| Observabilidad | Prometheus, Grafana, OpenTelemetry Collector, Loki y clientes, opcional para desarrollo/servicios locales, sin exposición pública. |

## 10. Bases de datos, datos y servicios

| Grupo | Candidatos |
|---|---|
| Relacionales | PostgreSQL/psql, MySQL/MariaDB, SQLite, DuckDB, SQL Server tools/servidor donde oficialmente viable; PostGIS, pgvector como extensiones evaluadas. Migraciones y SQL: dbmate, Atlas (edición comunitaria), SQLFluff, usql, Harlequin. |
| No relacionales | Redis o Valkey, MongoDB, Elasticsearch/OpenSearch, ClickHouse, Neo4j, Cassandra, Qdrant, Milvus, Chroma para dev según licencia/coste. |
| Clientes gráficos | DBeaver, Beekeeper Studio, pgAdmin, MySQL Workbench, DataGrip (licencia), Redis Insight, MongoDB Compass, TablePlus donde soportado. |
| Mensajería/servicios | RabbitMQ, Kafka, NATS, MinIO/equivalentes, localstack, mailpit; ejecutar de forma aislada en dev cuando convenga. |
| Ingeniería de datos | dbt, Apache Airflow, Spark, Polars, Arrow, Kafka CLI, DVC; instalación por entorno de proyecto o contenedor según coste. |
| Reglas | Instalar cliente no inicia servidor. Servicios locales, datos, puertos, cuentas y backups explícitos; no credenciales default ni exposición pública. |

## 11. Productividad, multimedia y escritorio general

| Grupo | Candidatos |
|---|---|
| Navegadores | Firefox, Chromium, Google Chrome, Brave, Vivaldi, Edge; respetar licencia, fuente y navegador predeterminado. |
| Comunicación | Thunderbird, Evolution, Slack, Discord, Zoom, Teams (web/PWA o canal compatible), Signal, Telegram; opciones sin duplicación obligatoria, cuentas manuales. |
| Documentos | LibreOffice, OnlyOffice, Okular, Evince/Papers, Zathura, PDF tools, Zotero; evaluar extensiones y licencias. |
| Notas | Obsidian, Joplin, Logseq, Standard Notes, Kate/Markdown editor; sincronización opt-in. |
| Imagen/diseño | GIMP, Krita, Inkscape, Blender, FreeCAD, Darktable, RawTherapee, ImageMagick, design web/PWA cuando viable. |
| Audio/video | VLC, mpv, FFmpeg, Audacity, Kdenlive, HandBrake, OBS, PipeWire utilities, codecs sujetos a licencias, no incluir protegidos sin permiso. |
| Archivos | Ark/File Roller, p7zip/alternativas, Nextcloud desktop, Syncthing, rclone, SMB/NFS clients, archivado y cifrado. |
| Accesorios | Calculadora, reloj, calendario, escaneo/impresión (CUPS, SANE si requerido), gestor de contraseñas, utilidades pantalla/batería. CopyQ, espanso (evaluar en Wayland). |

## 12. Presets editables (candidatos)

- Minimal: base, escritorio elegido, terminal, navegador, red, editor básico.
- General Developer: minimal + Git, shell, terminal utils, build tools, editor, runtimes seleccionados.
- Frontend/Mobile: Node/Bun, TypeScript, gestor elegido, browser dev tools; Android/Flutter opt-in.
- Backend: Python/Go/Rust/Java/.NET/PHP según usuario, DB clients, API tools, containers opcionales.
- Data/ML: Python env manager, Jupyter, datos/ML, Git, DB client, GPU opcional.
- Agentic AI: herramientas AI seleccionadas, Python/Node/Bun según dependencia, MCP tooling, inferencia local opcional.
- Platform/DevOps: containers, cloud CLI, IaC, SSH, kubectl, observability opt-in.
- Gaming: Steam/Proton, Vulkan/driver, herramientas adicionales elegidas.
- Custom: crear desde cero, importar perfil, quitar cualquier opcional.

## 13. Contrato del catálogo estructurado (a diseñar y validar)

Cada entrada lógica requerirá campos equivalentes a:
- ID estable, nombre, resumen, categoría, alias, upstream/proveedor, fuentes primarias y fecha de revisión.
- Estado de candidato/soporte, software libre/propietario/otros términos, licencia (SPDX si conocida), URL a licencia, evidencia redistribución permitida, modalidad incluir ISO/descargar/manual.
- Variantes por edición/base exacta, arquitectura, versión kernel/driver cuando corresponda; versiones upstream/paquete, constraints, channel y package IDs reales.
- Método de instalación autorizado, fuente/repo/key verification, scope (usuario/sistema/entorno/contenedor), dependencias, conflictos, alternativas, compatibilidad con hardware.
- Requiere red, cuenta, aceptación manual, auth, reinicio, servicios/puertos; configuración/dotfiles, tamaño y consumo estimados; datos o secretos requeridos nunca en catálogo.
- Plan/installer/updater/remover/detector/verify, retry y rollback si existe; conservar personalizaciones/datos, test ID, nivel de evidencia, last-tested, limitaciones, owners/mantenimiento.

El formato exacto (JSON/YAML/u otro), esquema, versionado, contratos y organización son decisiones de investigación. Construir catálogo machine-readable y generar documentación de compatibilidad desde él cuando sea práctico; validar en CI. No almacenar scripts de terceros sin revisión ni ejecutar texto arbitrario suministrado por perfil.

## 14. Estado por candidato

Todos los nombres anteriores empiezan como **Candidate / unverified**. Los agentes deben resolver automáticamente o documentar las variantes identificables, clasificar prioridad y exclusividad, registrar herramientas no soportadas, y generar la matriz por versión de zmxOS. No es obligatorio certificar todo en la primera release; sí es obligatorio no perder su trazabilidad y no ofrecerlo como probado sin evidencia.
