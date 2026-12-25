# Requisitos de zmxOS

**Carácter:** contrato de producto inicial. MUST = objetivo obligatorio para declarar la capacidad como soportada; SHOULD = preferencia que admite justificación; MAY = extensión opcional. Las prioridades P0/P1/P2 son propuestas de planificación, no promesas de una primera release. El plan debe distinguir alcance completo y MVP, y preservar todos los requisitos diferidos.

## R01. Ediciones y ciclo de vida (P0)

- MUST ofrecer el mismo producto en tres ediciones objetivo: base Debian/APT, Fedora/DNF y Arch/Pacman. Una ISO por base, no por desktop; arquitecturas adicionales se evalúan aparte. El sistema debe identificar claramente edición, versión zmxOS, upstream exacto, kernel, fecha y build.
- MUST heredar repositorios, resolución de dependencias, kernel, componentes base y actualizaciones upstream. Usar gestores nativos y mecanismos documentados; no administrar una misma raíz con gestores incompatibles.
- MUST separar componentes comunes de adaptaciones específicas, con un contrato de capacidades, errores, planificación y validación. No asumir un stack, lenguaje ni sistema de instalación concreto.
- MUST publicar matriz versionada por release y edición. Distinguir software candidato, documentado, verificado en VM y verificado en hardware. Arch debe identificar snapshot y estrategia de actualización coherente; evitar partial upgrades.
- SHOULD ofrecer experiencia visual, perfiles y catálogo consistentes. Desviaciones necesarias deben explicarse. Flatpak/Flathub, gestores de lenguajes y canales de terceros pueden coexistir sin reemplazar el gestor nativo.
- Definir política de releases, EOL, migración, upstream EOL y actualización del componente zmxOS. No prometer migrar in-place entre Debian/Fedora/Arch: exportar perfil y reinstalar es la alternativa base.

## R02. Medios, Live y asistente de instalación (P0)

- ISO arrancable con modo Live/rescate y asistente gráfico; utilidad básica de red, almacenamiento, logs y diagnóstico disponible. Investigar construcción, bootloaders y soporte UEFI, Secure Boot y legado BIOS. No declarar soporte sin pruebas.
- Flujos fresh install, disco completo, particionado manual y coexistencia/dual boot si se certifica; enumerar físicamente discos, tamaños, particiones y volúmenes; confirmar cualquier formato/operación irreversible. Nunca modificar discos o particiones sin consentimiento.
- Ofrecer cifrado completo/de volúmenes, contraseñas seguras, swap/hibernación si se valida, selección de filesystem, usuario, idioma, teclado, zona horaria, reloj, nombre de equipo, red y accesibilidad. Investigar LUKS, ext4/Btrfs, EFI, recuperación de claves y compatibilidad, no imponerlos sin ADR.
- Instalar una base mínima usable sin módulos opcionales. Seleccionar escritorio, perfil visual, apps, shell, runtimes, herramientas, IA, GPU, gaming, infra y productividad. Permitir seleccionar, deseleccionar y revisar todo antes de aplicar.
- Filtrar catálogo por edición/upstream/arquitectura/hardware; niveles Certified/Supported/Experimental/Unsupported visibles; opciones no disponibles muestran razón y alternativa. Mostrar tamaño de descarga/espacio aproximado, fuente/licencia, privilegios, servicios y efectos relevantes.
- Diferenciar instalación online y offline; el medio debe poder arrancar y diagnosticar sin conexión y, si se promete instalación offline, instalar una base funcional sin red. Incluir firmware de arranque/red redistribuible cuando viable. Módulos online se pueden aplazar; no dejar un sistema inutilizable por fallo de descarga.
- Modo de prueba de hardware sin tocar disco. Detectar red, GPU y almacenamiento antes de particionar; ofrecer modo gráfico básico, accesibilidad, error comprensible, ayuda y ruta de rescate.
- Plan previo de acciones, progreso por etapa, logs redactados y recuperación/reintento. Cancelación segura en fases no destructivas. No ocultar errores ni declarar éxito parcial como completo.
- Importar un perfil previo; mostrar diferencias y permitir aceptar, omitir o resolver conflictos. Instalación no debe requerir cuenta cloud o registro de zmxOS.

## R03. Escritorio y personalización (P0/P1)

- Sesiones candidatas: KDE Plasma, GNOME, Hyprland, COSMIC, Xfce, Sway; investigar más según valor. Wayland es protocolo, no desktop; considerar X11/XWayland donde proceda y se soporte. No asumir igualdad entre bases o GPUs.
- MUST ofrecer elección de sesiones verificadas; MAY permitir varios desktops con selección al login. Gestionar display manager, sesión por defecto, portals, keyrings, notificaciones, red, Bluetooth, audio, accesibilidad, pantalla de bloqueo, energía, polkit y screen sharing. Evitar conflictos de agentes de sesión y configuraciones.
- Para compositores (Hyprland/Sway), construir perfiles funcionales con panel/barra, lanzador, notificaciones, lock/idle, indicadores, wallpaper, clipboard, file manager, screenshot, monitor y audio. No imponer una copia de Omarchy.
- Temas: claro/oscuro, color/acento, iconos, fuentes redistribuibles, wallpaper, panel/dock, tiling/flotante, gestos, teclas, escalado, pantallas múltiples, HiDPI, accesibilidad. Proveer presets originales, editar sin perder cambios personales y restablecer solo configuración propia. Documentar capacidades que no pueden compartirse.
- Seleccionar apps predeterminadas por tipo: terminal, shell, navegador, explorador, editor y asociaciones. Permitir cambiar después. No sustituir una preferencia sin petición.
- Sesión de recuperación o mecanismo para volver a una sesión funcional tras cambios de driver/compositor. Priorizar una solución ya mantenida, con bajo consumo de recursos.

## R04. Catálogo y aprovisionamiento (P0)

- Un catálogo central versionado, consumible por instalador, gestor posterior y CLI/automatización si se aprueba. IDs estables independientes del nombre de paquete. Separar definición lógica, variantes por edición/versión, resolución y receta.
- Catálogo deberá modelar dependencias, alternativas exclusivas, conflictos, fuentes, versiones/constraints, arquitectura, licencia, redistribución, permisos, tamaño, soporte, condiciones, configuración, install/update/uninstall/verify/recovery y evidencia de compatibilidad.
- Resolver selección y mostrar transacción prevista. No ejecutar comandos arbitrarios de perfiles importados ni recetas remotas sin autenticación/verificación. Validar esquema y origen. Aprovisionar en orden, idempotente, observable, con reintentos y bloqueo concurrente seguro. Fallos dejan estados conocidos; describir límites de rollback de cada mecanismo.
- Usar fuentes nativas o de proveedores confiables; repositorios terceros opt-in, autenticados y acotados. Nunca deshabilitar validaciones TLS/GPG ni usar curl | sudo shell sin revisión y consentimiento. Evaluar AUR, Copr y otros canales como no equivalentes a repos oficiales.
- Gestionar instalaciones user-scope vs system-scope. No ejecutar agentes de código como root. Distinguir detección de una app preexistente y una instalada por zmxOS. No borrar dependencias o configuración del usuario al desinstalar sin vista previa.
- Mostrar versiones instaladas, disponibles, origen y estado. Permitir actualizaciones compatibles, varias versiones de runtimes por proyecto, pin/constraints cuando upstream lo permita, y desinstalación selectiva. Mantener consistencia de PATH y entorno de shell.
- Evitar duplicar paquetes nativos/Flatpak/env managers sin explicar la alternativa; no imponer un único gestor de lenguajes. Herramientas específicas están en SOFTWARE_CATALOG.md.

## R05. Drivers y hardware (P0)

- Diagnóstico en Live, preinstalación y sistema instalado: CPU/arquitectura, GPU iGPU/dGPU, memoria, almacenamiento/controladora, red Ethernet/Wi-Fi, Bluetooth, audio, webcam, pantallas/HID, batería y Secure Boot. Consultar identificadores PCI/USB, kernel, módulos y firmware; no depender únicamente de marcas.
- Aprovechar componentes del upstream (kernel, firmware, microcode, Mesa, ALSA y stack de audio, drivers). Proponer drivers compatibles por equipo y versión; distinguir driver de kernel, firmware y userspace. Seleccionar rama NVIDIA compatible, AMD/Intel, equipos híbridos y drivers externos según evidencia, no instalar uno universal.
- Hardware Center con inventario, estado de carga, driver recomendado/alternativas, origen, licencia, versión, validación y errores. Detectar firmware ausente y ofrecer alternativas si no redistribuible. Permitir optar por software propietario.
- Considerar módulos externos, compatibilidad ABI, recompilación y firma tras actualización (DKMS/akmods o mecanismos upstream), Secure Boot y MOK donde corresponda. No deshabilitar Secure Boot automáticamente ni prometer una firma sin proceso verificado.
- No flashear BIOS/firmware de dispositivos automáticamente; firmware update con consentimiento explícito, verificación y guía segura. Validar arranque, resolución/aceleración, red, audio y recuperación después de cambio de driver/kernel.
- Considerar laptops: energía, suspensión/resume, conectores USB-C y docks, monitores, escalado, teclado/touchpad, webcam/micrófono, hibernación si soportada. Documentar limitaciones por equipo.

## R06. GPU Computing e IA local (P1)

- Módulo independiente de drivers y de AI Tools. NVIDIA CUDA, AMD ROCm (explícitamente requerido), Intel oneAPI/Level Zero, OpenCL, Vulkan; investigar versiones, GPU/arquitecturas reconocidas, kernel/driver, bibliotecas y restricciones. No asumir compatibilidad ROCm por tener GPU AMD ni instalar CUDA sin hardware adecuado.
- Selección de toolkit y bibliotecas de desarrollo (HIP, cuDNN, TensorRT, rocBLAS/MIOpen, etc., solo donde compatible), aceleración para contenedores, instalación de runtimes CPU/GPU y validación con prueba mínima real, no únicamente detectar dispositivo.
- Ofrecer frameworks/servidores de inferencia, gestión de modelos, runtimes y herramientas descritas en catálogo. Modelos y datasets son descargas separadas con tamaño/licencia/control; no descargar pesos masivos por defecto.
- Informar si prueba se ejecuta en CPU por fallback en lugar de GPU. Cómputo GPU y gaming independientes: no requerir CUDA/ROCm para Steam.
- Agentes AI opt-in (Codex, Claude Code, OpenCode, Hermes y otros candidatos); verificar identidad exacta, canal oficial, sistema soportado, términos, autenticación, permisos y costes potenciales. Nunca incluir tokens, cuentas, API keys, aceptación automática de términos ni permisos globales. Ejecutar en usuario normal.
- Provisionar MCP/herramientas de IA solo elegidas y explícitamente configuradas; mostrar acceso a red y archivos, separar credenciales de perfiles versionados.

## R07. Módulos de desarrollo e infraestructura (P0/P1)

- Lenguajes, compiladores, depuradores, build tools, control de versiones, editores, terminales, shells, package/version managers, SDK, datos/ML, DB y tooling de APIs; ofrecer perfiles recomendados editables en lugar de bundles forzosos. Ver SOFTWARE_CATALOG.md.
- Versionar runtimes de forma compatible con proyectos, entornos de Python aislados (uv/Conda etc.), JS con Node/Bun y package manager seleccionable, múltiples toolchains. Prueba mínima de ejecución/compilación y respeto a proyectos existentes.
- Contenedores/VMs y DevOps opcionales: Docker, Podman, Distrobox/toolbox si viable, Compose, KVM/QEMU, cloud CLIs, IaC, Kubernetes, SSH. Informar que grupo Docker puede equivaler a privilegios elevados; considerar rootless; no exponer servicios/DB a la red sin decisión.
- Herramientas de bases de datos locales y clientes. Permitir iniciar/detener servicios, distinguir instalar binario de crear servidor, evitar contraseñas por defecto. Credenciales cloud/SSH siempre a cargo del usuario, nunca exportadas.
- Acceso a herramientas alternativas de otra distro puede evaluarse mediante contenedores aislados, no mediante mezclar paquetes en host.

## R08. Gaming (P1)

- Módulo completamente opcional, independiente de dev/IA/compute. Steam + Proton son requisitos explícitos del catálogo; investigar canales y soporte en las tres ediciones.
- Ofrecer Proton oficial integrado a Steam; opciones comunitarias (Proton-GE, ProtonUp-Qt) sujetas a evaluación; Lutris, Heroic, Wine, Gamescope, GameMode, MangoHud y otros candidatos.
- Resolver dependencias de Vulkan, bibliotecas gráficas de 32 bits/multilib si corresponde a edición/arquitectura, drivers y audio. Validar GPU y prerrequisitos. No prometer que cualquier juego, DRM o anti-cheat funcione.
- No descargar juegos, iniciar cuentas, aceptar licencias de terceros o instalar contenido sin elección expresa. Identificar requisitos de almacenamiento, red y pruebas que necesitan cuenta/test físico.

## R09. Gestión posterior / Control Center (P1)

- Una experiencia consistente que permita instalar, actualizar y quitar módulos; administrar perfiles, desktop, hardware, AI, gaming, dev, DB, virtualización, repositorios, updates, almacenamiento y recuperación. No se requiere una app monolítica si otra aproximación cumple UX y mantenibilidad.
- Motor común al instalador y gestor posterior. Privilegios mínimos; elevar solo operaciones específicas, con autenticación nativa. Separar interfaz del ejecutor privilegiado, validar parámetros y evitar inyección de comandos.
- Vista de estado deseado vs detectado, plan/diff y resultado. Detectar modificaciones externas; permitir conservarlas o reconciliar explícitamente. No sobrescribir dotfiles completos sin copia y decisión.
- Integrar herramientas nativas en vez de duplicarlas cuando satisfacen el requisito. Diagnósticos y ayuda visibles; baja carga en idle, sin servicios de fondo superfluos.
- CLI o interfaz declarativa de automatización es deseable para gestionar perfiles sin UI. Debe compartir validación y no crear una segunda fuente de verdad.

## R10. Perfiles, portabilidad y gestión de estado (P0/P1)

- Importar/exportar un formato versionado, editable y validable; nombres lógicos de herramientas, restricciones de versión, módulos, escritorio, preferencias/dotfiles propios, lista de fuentes declaradas, estado de hardware (opcional y sanitizado), estrategia de migración y compatibilidad de edición. Guardar lock/manifest separado si permite reconstrucción exacta.
- Perfil portable expresa intención; no garantiza la misma versión binaria en otra distro. Si falta algo, generar informe de diferenciación y opciones, no silently sustituir. Soportar validación, diff, dry-run y aplicación incremental.
- Nunca exportar contraseñas, tokens, cookies, API keys, SSH privadas, historiales sensibles, rutas/identificadores privados no requeridos. No pedir credenciales para crear perfil. Claves y datos personales se migran por mecanismo explícito/externo protegido.
- Distinguir perfiles oficiales (general, frontend, backend, data/ML, platform, AI, gaming, minimal) de perfiles de usuario y comunitarios. Los presets son ejemplos editables, no bundles obligatorios. Versionar schema y migraciones.

## R11. Actualizaciones, recuperación y almacenamiento (P0)

- Actualización upstream respetando edition, kernel, módulos externos y políticas nativas. Mostrar cambios, espacio, reinicio, riesgo y EOL; no auto-upgrade mayor sin consentimiento. Investigar actualizaciones de zmxOS desacopladas de paquetes upstream y recuperación si un upgrade falla.
- Definir estrategia de snapshots/restauración, kernels previos, rescate Live y backup antes de cambios críticos. Snapshots no sustituyen backup; verificar restauración de datos y boot. Si el filesystem no permite rollback transaccional, explicar límites y utilizar alternativa documentada.
- Gestionar backups locales/remotos, calendario opcional, cifrado de respaldos y restauración selectiva. Montajes externos/NAS, SMB/NFS y sincronización si se seleccionan. Proteger credenciales. No habilitar exposición de servicios por defecto.
- Guía de reinstalación, migración de perfiles y recuperación de datos, diagnóstico de espacio insuficiente, fallo de red, arranque, GPU, filesystem; conservar logs relevantes sin secretos.

## R12. Seguridad, privacidad y confianza (P0)

- Base mínima segura, cuenta no-root, políticas de escalado/Polkit/sudo según base, firewall apropiado con opciones de configuración. SSH, servicios y administración remota no expuestos ni abiertos sin selección. No desactivar SELinux/AppArmor u otros controles upstream para resolver problemas sin análisis, advertencia y decisión explícita.
- Firma de ISOs/manifiestos, hashes, provenance/SBOM y verificaciones de repositorios/artefactos; estrategia de llaves de firma, rotación y revocación. Separar credenciales de CI y publicaciones, menor privilegio; no secretos en Git/build logs/imágenes.
- Política de CVEs, actualizaciones críticas, cadena de suministro, fuentes de confianza, reporting de seguridad y EOL. Evaluar licencias de cada redistribución y marcas; separar descargar desde origen vs empaquetar; validar obligaciones de fuentes y avisos. No distribuir binarios sin derechos.
- Telemetría off por defecto y opt-in granular si se implementa; definir datos, propósito, retención y revocación. Diagnósticos exportados localmente con redacción de identidad, tokens, IPs/rutas personales; preview previo a compartir.
- Aplicar mínimos privilegios a agentes, containers, servicios, drivers y recetas de paquetes. No confiar en scripts/catálogos comunitarios por default; validar entradas, impedir path traversal, escalamiento, ejecución de código arbitrario y filtraciones.

## R13. Construcción, QA y distribución (P0)

- Pipeline para construir las tres ediciones desde inputs versionados; detectar fallos, logs, entorno de build, manifest de paquetes, versiones, checksums, historial, y artefactos asociados al commit exacto. Evaluar reproducibilidad bit a bit vs reproducibilidad funcional; registrar fuentes no deterministas.
- Separar builds de release y experimentos; publicar solo artefactos verificados, sin credenciales ni datos de la máquina de build. Diseñar hosting/retención de ISOs grandes, coste y estrategia de releases.
- Pruebas automatizadas en VM, tests unitarios/integración del catálogo/resolver, instalación y reinicio, actualización, reintento, recuperación, perfiles, desktop y seguridad. Matriz representativa y pairwise/risk-based en lugar de producto cartesiano completo. Pruebas físicas para GPU, Wi-Fi, audio, suspensión, Secure Boot y peripherals cuando necesario.
- Documentar instalación, requisitos mínimos, limitaciones, matriz por release, métodos de reporte y reproducibilidad. Repositorio público debe distinguir estado experimental, roadmap y releases estables.
- Los criterios concretos están en ACCEPTANCE_CRITERIA.md. No elevar a Certified una combinación sin evidencia.

## R14. Requisitos no funcionales

- Mantenibilidad: contratos y singular source of truth; cantidad mínima de forks, adapters y servicios. Evaluar esfuerzo por base y coste de soporte. No microservicios/Kubernetes/IA por defecto para aprovisionar paquetes.
- Rendimiento: establecer métricas y presupuestos medibles de tamaño ISO, tiempo, consumo en idle, RAM/CPU/disco de instalación; distinguir velocidad de red e instalación. No inventar mínimos antes de pruebas.
- Robustez: validate-before-apply, operaciones idempotentes y serializadas cuando sea necesario; errores útiles, rollback documentado; no falsear resultados.
- Accesibilidad e internacionalización: navegación de teclado, contraste, escalado, textos localizables (español/inglés candidatos), logs comprensibles y defaults razonables. UI original y moderna.
- Observabilidad: logs locales por fase, artefactos de QA, exit codes, versiones y resultados de verificación. Sin información sensible ni envío automático.
- Operabilidad: instalar en máquina propia sin acceso de red no previsto, sin infraestructura remota obligatoria de zmxOS; mantener manualmente con herramientas upstream.
- Extensibilidad: agregar una herramienta o edición futura mediante contrato y pruebas, sin asumir que se necesite ahora. Facilitar aportes comunitarios, revisión de fuentes y cambios de catálogo.

## Decisiones de planeación requeridas

Definir MVP y hitos con trazabilidad de todos los Rxx. Justificar primera edición, versiones, arquitectura CPU, ISO tooling, installer, desktop(s), recuperación, catálogos, UI, permisos, paquetes y QA; no asumir elecciones todavía. Registrar requisitos no aplicables, diferidos y bloqueos. El objetivo final sigue siendo las tres ediciones y la selección modular.
